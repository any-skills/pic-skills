#!/usr/bin/env python3
"""投稿前体检 (self-check) —— pic-skills

两种模式:

1) 静态检查绘图源码(无需任何第三方依赖):
       python scripts/self_check.py --source my_plot.py
   检测:jet/rainbow 色带、缺失 pdf.fonttype、字号过小、savefig 缺 dpi、
         高饱和纯色。

2) 检查输出图像文件:
       python scripts/self_check.py figure1.pdf --journal nature --column single
   检测:物理尺寸是否命中期刊版心、位图 dpi、PDF 字体是否嵌入。
   (PDF/位图检查会用到可选依赖 pypdf / Pillow,缺失时优雅降级为提示。)

退出码:发现 ERROR 级问题返回 1,否则 0(WARN 不影响退出码)。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

MM_PER_IN = 25.4
PT_PER_IN = 72.0

# 期刊版心宽度(mm),与 references/profiles.md 保持一致
JOURNAL_COLUMNS = {
    "nature":   {"single": 89,  "double": 183, "tiff_dpi": 600},
    "science":  {"single": 57,  "double": 121, "tiff_dpi": 600},
    "cell":     {"single": 85,  "double": 174, "tiff_dpi": 300},
    "pnas":     {"single": 87,  "double": 178, "tiff_dpi": 600},
    "elsevier": {"single": 90,  "double": 190, "tiff_dpi": 300},
    "ieee":     {"single": 88,  "double": 181, "tiff_dpi": 600},
}

BANNED_CMAPS = ["jet", "rainbow", "gist_rainbow", "hsv", "nipy_spectral", "gist_ncar"]
# 高饱和纯色(RGB 分量非 0 即 255),审稿人常挑剔
BANNED_HEX = {"#ff0000", "#00ff00", "#0000ff", "#ffff00", "#ff00ff", "#00ffff"}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warns: list[str] = []
        self.oks: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warns.append(msg)

    def ok(self, msg: str) -> None:
        self.oks.append(msg)

    def flush(self) -> int:
        for m in self.oks:
            print(f"  \033[32m✓\033[0m {m}")
        for m in self.warns:
            print(f"  \033[33m⚠ WARN\033[0m {m}")
        for m in self.errors:
            print(f"  \033[31m✗ ERROR\033[0m {m}")
        print()
        if self.errors:
            print(f"体检结果:\033[31m{len(self.errors)} 项错误\033[0m, "
                  f"{len(self.warns)} 项警告")
            return 1
        if self.warns:
            print(f"体检结果:\033[33m通过(含 {len(self.warns)} 项警告)\033[0m")
        else:
            print("体检结果:\033[32m全部通过 ✓\033[0m")
        return 0


# --------------------------------------------------------------------------- #
# 模式 1:静态源码检查
# --------------------------------------------------------------------------- #
def check_source(path: Path, rep: Report) -> None:
    if not path.exists():
        rep.error(f"源文件不存在:{path}")
        return
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()

    # 1. 禁用色带
    hit_banned = False
    for i, line in enumerate(lines, 1):
        for name in BANNED_CMAPS:
            if re.search(rf"""cmap\s*=\s*['"]{name}['"]""", line) or \
               re.search(rf"""\bcm\.{name}\b""", line):
                rep.error(f"L{i}: 使用了被顶刊反对的色带 '{name}' —— "
                          f"改用 viridis / cmc.batlow(连续)或 RdBu_r / cmc.roma(发散)")
                hit_banned = True
    if not hit_banned:
        rep.ok("未使用 jet/rainbow 等被禁色带")

    # 2. 高饱和纯色
    for i, line in enumerate(lines, 1):
        for hx in re.findall(r"#[0-9a-fA-F]{6}", line):
            if hx.lower() in BANNED_HEX:
                rep.warn(f"L{i}: 高饱和纯色 {hx} 易被编辑挑剔,建议降饱和"
                         f"(见 setup.md 的 desaturate_hex)")

    # 3. 是否导出 PDF/SVG,若是则必须设 fonttype
    saves_pdf = bool(re.search(r"""savefig\([^)]*\.pdf""", text))
    saves_svg = bool(re.search(r"""savefig\([^)]*\.svg""", text))
    if saves_pdf:
        if "pdf.fonttype" not in text:
            rep.warn("导出了 PDF 但未设置 pdf.fonttype=42 —— "
                     "文字在 Illustrator 中将不可编辑(变曲线)")
        elif re.search(r"pdf\.fonttype['\"]?\s*[:=]\s*42", text):
            rep.ok("已设置 pdf.fonttype=42(文字可编辑)")
    if saves_svg and "svg.fonttype" not in text:
        rep.warn("导出了 SVG 但未设置 svg.fonttype='none'(文字可能被转为路径)")

    # 4. 字号过小
    for i, line in enumerate(lines, 1):
        for m in re.finditer(r"""(?:fontsize|font\.size|labelsize)['"]?\s*[:=]\s*(\d+(?:\.\d+)?)""", line):
            size = float(m.group(1))
            if size < 5:
                rep.error(f"L{i}: 字号 {size}pt 过小,缩到最终尺寸后不可读(应 ≥ 5pt,正文 ≥ 7pt)")
            elif size < 7:
                rep.warn(f"L{i}: 字号 {size}pt 偏小,顶刊正文建议 ≥ 7pt")

    # 5. savefig 位图缺 dpi(且未全局设 savefig.dpi)
    global_dpi = bool(re.search(r"savefig\.dpi", text)) or bool(re.search(r"figure\.dpi", text))
    for i, line in enumerate(lines, 1):
        m = re.search(r"""savefig\(([^)]*\.(?:png|tiff|tif|jpg|jpeg)['"][^)]*)\)""", line)
        if m and "dpi" not in m.group(1) and not global_dpi:
            rep.warn(f"L{i}: 导出位图未显式指定 dpi,且未全局设置 savefig.dpi —— "
                     f"建议 dpi=300(位图)或 600(线稿/TIFF)")

    # 6. 是否 despine(去冗余,提示级)
    if "despine" not in text and "spines" not in text:
        rep.warn("未见 sns.despine() 或手动去边框 —— 顶刊通常去掉上/右边框")


# --------------------------------------------------------------------------- #
# 模式 2:输出文件检查
# --------------------------------------------------------------------------- #
def _check_column(width_mm: float, journal: str, column: str, rep: Report) -> None:
    if journal is None:
        rep.ok(f"物理宽度 {width_mm:.1f} mm(未指定期刊,跳过版心比对)")
        return
    spec = JOURNAL_COLUMNS.get(journal.lower())
    if spec is None:
        rep.warn(f"未知期刊 '{journal}',已知:{', '.join(JOURNAL_COLUMNS)}")
        return
    target = spec[column]
    tol = target * 0.05  # 5% 容差
    if abs(width_mm - target) <= tol:
        rep.ok(f"宽度 {width_mm:.1f} mm 命中 {journal} {column} 栏({target} mm)")
    else:
        rep.warn(f"宽度 {width_mm:.1f} mm 偏离 {journal} {column} 栏目标 "
                 f"{target} mm(容差 ±{tol:.1f} mm)")


def check_pdf(path: Path, journal, column, rep: Report) -> None:
    reader = None
    try:
        from pypdf import PdfReader  # type: ignore
        reader = PdfReader(str(path))
    except Exception:
        try:
            from PyPDF2 import PdfReader  # type: ignore
            reader = PdfReader(str(path))
        except Exception:
            rep.warn("未安装 pypdf/PyPDF2,跳过 PDF 尺寸与字体检查"
                     "(pip install pypdf)")
            return
    try:
        box = reader.pages[0].mediabox
        w_mm = float(box.width) / PT_PER_IN * MM_PER_IN
        h_mm = float(box.height) / PT_PER_IN * MM_PER_IN
        rep.ok(f"PDF 页面 {w_mm:.1f} × {h_mm:.1f} mm")
        _check_column(w_mm, journal, column, rep)
    except Exception as e:  # noqa: BLE001
        rep.warn(f"无法读取 PDF 页面尺寸:{e}")

    # 字体嵌入检查
    try:
        embedded, non_embedded = _pdf_font_status(reader)
        if non_embedded:
            rep.warn(f"检测到疑似未嵌入字体:{', '.join(sorted(non_embedded)[:5])} —— "
                     f"确认已设 pdf.fonttype=42")
        elif embedded:
            rep.ok(f"字体已嵌入({len(embedded)} 个)")
    except Exception:
        pass  # 字体检查为尽力而为


def _pdf_font_status(reader):
    embedded, non_embedded = set(), set()
    for page in reader.pages:
        res = page.get("/Resources")
        if not res:
            continue
        fonts = res.get("/Font")
        if not fonts:
            continue
        for f in fonts.values():
            obj = f.get_object()
            name = str(obj.get("/BaseFont", "?"))
            desc = obj.get("/FontDescriptor")
            desc = desc.get_object() if desc else None
            descs = [desc]
            for key in ("/DescendantFonts",):
                if key in obj:
                    for df in obj[key]:
                        d = df.get_object().get("/FontDescriptor")
                        if d:
                            descs.append(d.get_object())
            has = any(d and any(k in d for k in ("/FontFile", "/FontFile2", "/FontFile3"))
                      for d in descs if d)
            (embedded if has else non_embedded).add(name.lstrip("/"))
    return embedded, non_embedded


def check_raster(path: Path, journal, column, rep: Report) -> None:
    try:
        from PIL import Image  # type: ignore
    except Exception:
        rep.warn("未安装 Pillow,跳过位图 dpi/尺寸检查(pip install Pillow)")
        return
    try:
        with Image.open(path) as im:
            px_w, px_h = im.size
            dpi = im.info.get("dpi")
    except Exception as e:  # noqa: BLE001
        rep.error(f"无法打开图像:{e}")
        return

    if not dpi or dpi[0] in (0, None):
        rep.warn(f"图像未写入 dpi 元数据({px_w}×{px_h}px);"
                 f"无法核算物理尺寸,建议 savefig 时显式指定 dpi")
        return
    dpi_x = float(dpi[0])
    dpi_r = round(dpi_x)  # pHYs 以 px/m 存储,反算有浮点舍入,取整比较
    min_dpi = 600 if path.suffix.lower() in (".tif", ".tiff") else 300
    if dpi_r < 300:
        rep.error(f"分辨率 {dpi_r} dpi 过低,投稿要求 ≥ 300 dpi")
    elif dpi_r < min_dpi:
        rep.warn(f"分辨率 {dpi_r} dpi;{path.suffix} 建议 ≥ {min_dpi} dpi")
    else:
        rep.ok(f"分辨率 {dpi_r} dpi")
    w_mm = px_w / dpi_x * MM_PER_IN
    rep.ok(f"物理宽度 {w_mm:.1f} mm({px_w}px @ {dpi_x:.0f}dpi)")
    _check_column(w_mm, journal, column, rep)


def check_svg(path: Path, journal, column, rep: Report) -> None:
    text = path.read_text(encoding="utf-8", errors="replace")[:2000]
    m = re.search(r'width\s*=\s*"([\d.]+)(pt|mm|px|in)?"', text)
    if not m:
        rep.warn("无法从 SVG 解析 width 属性")
        return
    val, unit = float(m.group(1)), (m.group(2) or "px")
    mm = {"mm": val, "pt": val / PT_PER_IN * MM_PER_IN,
          "in": val * MM_PER_IN, "px": val / 96 * MM_PER_IN}[unit]
    rep.ok(f"SVG 宽度 ≈ {mm:.1f} mm({val}{unit})")
    _check_column(mm, journal, column, rep)
    if 'font-family' in text or 'style' in text:
        rep.ok("SVG 含字体样式(确认导出时 svg.fonttype='none')")


def check_output(path: Path, journal, column, rep: Report) -> None:
    if not path.exists():
        rep.error(f"文件不存在:{path}")
        return
    ext = path.suffix.lower()
    if ext == ".pdf":
        check_pdf(path, journal, column, rep)
    elif ext in (".png", ".tif", ".tiff", ".jpg", ".jpeg"):
        check_raster(path, journal, column, rep)
    elif ext == ".svg":
        check_svg(path, journal, column, rep)
    else:
        rep.warn(f"不支持的文件类型 {ext},仅支持 .pdf/.svg/.png/.tiff/.jpg")


# --------------------------------------------------------------------------- #
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        description="pic-skills 投稿前体检:静态检查源码或校验输出图像。")
    ap.add_argument("files", nargs="*", help="要检查的输出图像文件(.pdf/.svg/.png/.tiff)")
    ap.add_argument("--source", metavar="PLOT.py", help="静态检查绘图源码")
    ap.add_argument("--journal", default=None,
                    help="目标期刊(nature/science/cell/pnas/elsevier/ieee)")
    ap.add_argument("--column", default="single", choices=["single", "double"],
                    help="单栏或双栏(默认 single)")
    args = ap.parse_args(argv)

    if not args.source and not args.files:
        ap.error("请提供 --source PLOT.py 或至少一个输出文件")

    overall = 0
    if args.source:
        print(f"\n\033[1m[源码检查] {args.source}\033[0m")
        rep = Report()
        check_source(Path(args.source), rep)
        overall |= rep.flush()

    for f in args.files:
        print(f"\n\033[1m[输出检查] {f}\033[0m")
        rep = Report()
        check_output(Path(f), args.journal, args.column, rep)
        overall |= rep.flush()

    return overall


if __name__ == "__main__":
    sys.exit(main())
