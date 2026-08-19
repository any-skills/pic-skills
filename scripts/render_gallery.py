#!/usr/bin/env python3
"""渲染示例画廊 & 代码回归测试 —— pic-skills

提取 references/*.md 中所有 ```python 代码块,在隔离子进程里执行,
把生成的图保存为 PNG,并汇总成 gallery/index.md。

- 需要交互/外部数据/三维渲染的块(plotly / pyvista / bpy / *.vtk)自动跳过。
- 缺少可选第三方库(如 brokenaxes / statannotations / ptitprince / networkx)
  的块记为「跳过(缺依赖)」,不算失败。
- 其余块若执行报错,记为「失败」,脚本以非零退出——可直接用于 CI。

用法:
    python scripts/render_gallery.py                 # 渲染全部
    python scripts/render_gallery.py references/type-line.md   # 只渲染指定文件
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF_DIR = ROOT / "references"
OUT_DIR = ROOT / "gallery"

# 命中这些标记的代码块跳过渲染(交互式 / 需外部数据 / 三维)
SKIP_TOKENS = ("import plotly", "plotly.", "import pyvista", "pyvista",
               "import bpy", ".vtk", "px.scatter", "px.")

BLOCK_RE = re.compile(r"```python\n(.*?)```", re.DOTALL)

# 注入到每个块前的公共前置:无头后端 + 合成数据 + 重定向 savefig/show
PREAMBLE = r"""
import os, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.figure as _mfig
import numpy as np
try:
    import pandas as pd
except Exception:
    pd = None
try:
    import seaborn as sns
except Exception:
    sns = None
np.random.seed(0)

# 为引用了裸变量(df / data / x / y / z)的示例块提供合成数据
if pd is not None:
    _n = 60
    _grp = ['Ctrl'] * _n + ['Drug A'] * _n + ['Drug B'] * _n + ['Drug C'] * _n
    _val = np.concatenate([np.random.normal(m, 0.8, _n) for m in (1.0, 1.8, 2.5, 1.4)])
    df = pd.DataFrame({
        'group': _grp,
        'value': _val,
        'x': np.random.normal(5, 1.5, _n * 4),
        'y': np.random.normal(5, 1.5, _n * 4),
        'z': np.random.normal(0, 1, _n * 4),
    })
x = np.random.normal(5, 1.5, 80)
y = 1.2 * x + np.random.normal(0, 1, 80)
z = np.random.normal(0, 1, 80)
data = np.random.rand(8, 8)

# 把所有 savefig / show 重定向到画廊 PNG
_OUT = os.environ['GALLERY_OUT']
_ALLOWED = ('dpi', 'bbox_inches', 'facecolor', 'pad_inches')
_orig_savefig = _mfig.Figure.savefig
def _patched_savefig(self, *a, **k):
    kk = {n: v for n, v in k.items() if n in _ALLOWED}
    kk.setdefault('dpi', 120)
    kk.setdefault('bbox_inches', 'tight')
    return _orig_savefig(self, _OUT, **kk)
_mfig.Figure.savefig = _patched_savefig
plt.savefig = lambda *a, **k: _patched_savefig(plt.gcf(), *a, **k)
plt.show = lambda *a, **k: _patched_savefig(plt.gcf())

# ---- 示例代码块开始 ----
"""

POSTAMBLE = r"""
# ---- 示例代码块结束 ----
import os as _os
if not _os.path.exists(_OUT):
    try:
        plt.gcf().savefig(_OUT, dpi=120, bbox_inches='tight')
    except Exception:
        pass
"""


class Result:
    def __init__(self, md_file, idx, status, png=None, reason=""):
        self.md_file = md_file
        self.idx = idx
        self.status = status  # 'ok' | 'skip' | 'skip-dep' | 'fail'
        self.png = png
        self.reason = reason


def should_skip(code: str) -> bool:
    return any(tok in code for tok in SKIP_TOKENS)


def run_block(md_file: Path, idx: int, code: str) -> Result:
    stem = md_file.stem
    if should_skip(code):
        return Result(md_file, idx, "skip", reason="交互式/需外部数据/三维渲染")

    OUT_DIR.mkdir(exist_ok=True)
    png = OUT_DIR / f"{stem}_{idx}.png"
    if png.exists():
        png.unlink()

    script = PREAMBLE + code + POSTAMBLE
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False,
                                     encoding="utf-8") as tf:
        tf.write(script)
        tmp_path = tf.name

    env = dict(os.environ, GALLERY_OUT=str(png), MPLBACKEND="Agg")
    try:
        proc = subprocess.run([sys.executable, tmp_path], env=env,
                              capture_output=True, text=True, timeout=120)
    finally:
        os.unlink(tmp_path)

    if proc.returncode == 0 and png.exists():
        return Result(md_file, idx, "ok", png=png)

    stderr = proc.stderr.strip()
    if "ModuleNotFoundError" in stderr or "No module named" in stderr:
        mod = re.search(r"No module named ['\"]([\w.]+)['\"]", stderr)
        return Result(md_file, idx, "skip-dep",
                      reason=f"缺少可选依赖 {mod.group(1) if mod else '?'}")
    last = stderr.splitlines()[-1] if stderr else "无输出且未生成图像"
    return Result(md_file, idx, "fail", reason=last)


def collect_files(argv) -> list[Path]:
    if argv:
        return [Path(a) if Path(a).is_absolute() else ROOT / a for a in argv]
    # 默认只渲染 type-*.md(每种图一个完整可运行范例)。
    # setup.md 是配置片段集合,非独立示例,需要时可显式传入。
    return sorted(REF_DIR.glob("type-*.md"))


def write_index(results: list[Result]) -> None:
    lines = ["# 示例画廊 (Gallery)", "",
             "> 由 `scripts/render_gallery.py` 自动生成,请勿手改。", ""]
    by_file: dict[str, list[Result]] = {}
    for r in results:
        by_file.setdefault(r.md_file.name, []).append(r)
    for fname, rs in by_file.items():
        imgs = [r for r in rs if r.status == "ok"]
        if not imgs:
            continue
        lines.append(f"## {fname}")
        lines.append("")
        for r in imgs:
            rel = r.png.relative_to(OUT_DIR)
            lines.append(f"![{r.png.stem}]({rel})")
            lines.append("")
    (OUT_DIR / "index.md").write_text("\n".join(lines), encoding="utf-8")


def main(argv=None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    files = collect_files(argv)
    results: list[Result] = []

    for md in files:
        if not md.exists():
            print(f"\033[33m跳过不存在的文件\033[0m {md}")
            continue
        blocks = BLOCK_RE.findall(md.read_text(encoding="utf-8"))
        for i, code in enumerate(blocks):
            r = run_block(md, i, code)
            results.append(r)
            icon = {"ok": "\033[32m✓\033[0m", "skip": "\033[90m·\033[0m",
                    "skip-dep": "\033[33m~\033[0m", "fail": "\033[31m✗\033[0m"}[r.status]
            tail = f" ({r.reason})" if r.reason else ""
            print(f"  {icon} {md.name} #{i}{tail}")

    OUT_DIR.mkdir(exist_ok=True)
    write_index(results)

    ok = sum(r.status == "ok" for r in results)
    skip = sum(r.status in ("skip", "skip-dep") for r in results)
    fail = [r for r in results if r.status == "fail"]
    print(f"\n渲染:{ok} 成功, {skip} 跳过, {len(fail)} 失败 → {OUT_DIR}/index.md")
    if fail:
        print("\033[31m失败块:\033[0m")
        for r in fail:
            print(f"  - {r.md_file.name} #{r.idx}: {r.reason}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
