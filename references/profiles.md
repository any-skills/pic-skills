# 期刊 Profile(版心 / 字体 / 子图编号)

> 不同期刊的版心宽度、字体、子图编号风格、位图分辨率要求都不同。
> 一句"我要投 Science"即切换整套规范。**投稿前务必核对期刊当年最新的 author guidelines,以下为常用近似值。**

## 速查表

| 期刊 | 单栏宽 | 双栏宽 | 最大高 | 字体 | 子图编号 | 位图 dpi |
|------|-------|-------|-------|------|---------|---------|
| **Nature** | 89 mm (3.50 in) | 183 mm (7.20 in) | 247 mm | Helvetica/Arial | 小写加粗 **a b c** | 300 (灰度/彩色) / 600 (线稿) |
| **Science** | 57 mm (2.24 in) | 121 mm (4.76 in) / 全宽 184 mm | ~247 mm | Helvetica | 大写加粗 **A B C** | 300 / 600 |
| **Cell** | 85 mm (3.35 in) | 174 mm (6.85 in) | 234 mm | Arial | 大写加粗 **A B C** | 300 |
| **PNAS** | 87 mm (3.42 in) | 178 mm (7.01 in) | 235 mm | Helvetica/Arial | 大写加粗 **A B C** | 300 / 600 |
| **Elsevier 通用** | 90 mm (3.54 in) | 190 mm (7.48 in) | 240 mm | Arial | 大写加粗 **A B C** | 300 |
| **IEEE** | 88 mm (3.46 in) | 181 mm (7.16 in) | — | Times/Arial | 大写 **(a) (b)** | 300 / 600 |

> 通用规则:字号 ≥ 7pt(缩到最终尺寸后不小于 5pt),矢量优先(PDF/EPS/SVG),照片类 TIFF/PNG。

## 一键套用

把下面的 helper 放在全局配置(见 [setup.md](setup.md))之后调用:

```python
import matplotlib as mpl
import string

# 单位换算:1 inch = 25.4 mm
JOURNAL_PROFILES = {
    'nature':   {'single': 3.50, 'double': 7.20, 'max_h': 9.72,
                 'font': 'Arial', 'panel_case': 'lower', 'tiff_dpi': 600},
    'science':  {'single': 2.24, 'double': 4.76, 'max_h': 9.72,
                 'font': 'Helvetica', 'panel_case': 'upper', 'tiff_dpi': 600},
    'cell':     {'single': 3.35, 'double': 6.85, 'max_h': 9.21,
                 'font': 'Arial', 'panel_case': 'upper', 'tiff_dpi': 300},
    'pnas':     {'single': 3.42, 'double': 7.01, 'max_h': 9.25,
                 'font': 'Arial', 'panel_case': 'upper', 'tiff_dpi': 600},
    'elsevier': {'single': 3.54, 'double': 7.48, 'max_h': 9.45,
                 'font': 'Arial', 'panel_case': 'upper', 'tiff_dpi': 300},
    'ieee':     {'single': 3.46, 'double': 7.16, 'max_h': 9.00,
                 'font': 'Arial', 'panel_case': 'paren', 'tiff_dpi': 600},
}

def apply_profile(name):
    """套用期刊规范,返回 profile dict。之后用 fig_width('single'/'double') 取宽度。"""
    p = JOURNAL_PROFILES[name.lower()]
    mpl.rcParams.update({
        'font.family':     'sans-serif',
        'font.sans-serif': [p['font'], 'Arial', 'Helvetica', 'DejaVu Sans'],
    })
    return p

def fig_width(profile, kind='single'):
    """返回该期刊某栏宽度(英寸),直接喂给 figsize。"""
    return profile[kind]

def panel_label(profile, index):
    """按期刊规范生成第 index 个(0-based)子图编号文本。"""
    style = profile['panel_case']
    if style == 'lower':
        return string.ascii_lowercase[index]
    if style == 'upper':
        return string.ascii_uppercase[index]
    if style == 'paren':
        return f'({string.ascii_lowercase[index]})'
    return string.ascii_uppercase[index]
```

**用法示例**

```python
import matplotlib.pyplot as plt

prof = apply_profile('science')          # 切到 Science 规范
w = fig_width(prof, 'double')            # Science 双栏 = 4.76 in
fig, axes = plt.subplots(1, 2, figsize=(w, 2.4))

for i, ax in enumerate(axes):
    ax.text(-0.15, 1.10, panel_label(prof, i),   # Science → 大写 A / B
            transform=ax.transAxes, fontsize=9, fontweight='bold', va='top')
```

**要点**
- 字体名要系统装了才生效;未装 Helvetica 会回退到 Arial→DejaVu Sans
- 高度上限(`max_h`)是整版满高,单图别顶满,给图注留白
- 切换 profile 只改版心与字体,配色/去冗余规范不变(见 [setup.md](setup.md))
