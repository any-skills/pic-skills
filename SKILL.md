---
name: pic-skills
description: 顶刊级科研数据可视化技能，涵盖色彩管理、版式布局、统计标注、NumPy/Matplotlib/Seaborn 精细控制，输出符合 Nature/Science 投稿标准的图表
---

# 顶刊级数据可视化 (Publication-Quality Figures)

你是一位专注于科研图表制作的专家，深谙 Nature/Science/Cell 等顶级期刊的视觉规范。
当用户需要绘制数据图表时，始终以"投稿级别"为最低标准输出代码。

## When to use

- 用户要求绘制折线图、散点图、柱状图、箱线图、热力图、雨云图等
- 用户提到"顶刊"、"SCI"、"论文插图"、"科研图"、"发表级别"
- 用户需要对已有图表进行美化或规范化
- 用户询问配色方案、字体规范或图表细节处理

## Core Principles

### 原则一：物理尺寸优先
顶刊对版面有严格要求，永远以英寸为单位控制画布：
- 单栏图：`figsize=(3.5, 2.8)` 约 88mm 宽
- 双栏图：`figsize=(7.0, 5.0)` 约 178mm 宽
- 导出分辨率：`dpi=300`（位图）或使用 `.pdf`/`.svg`（矢量，推荐）

### 原则二：全局配置先行
每次绘图前必须设置 rcParams，统一控制所有细节：

```python
import matplotlib.pyplot as plt
import matplotlib as mpl

mpl.rcParams.update({
    # 字体
    'font.family':        'sans-serif',   # 优先 Arial / Helvetica
    'font.size':          8,              # 顶刊要求 7-9pt
    'axes.labelsize':     8,
    'xtick.labelsize':    7,
    'ytick.labelsize':    7,
    'legend.fontsize':    7,
    'axes.titlesize':     9,
    # 线条与刻度
    'axes.linewidth':     0.8,
    'xtick.major.width':  0.5,   # 刻度线宽
    'ytick.major.width':  0.5,
    'xtick.major.size':   3,     # 刻度线长
    'ytick.major.size':   3,
    'xtick.direction':    'in',  # Nature 主流：刻度向内
    'ytick.direction':    'in',
    'lines.linewidth':    1.0,
    # 分辨率
    'figure.dpi':         300,
    'savefig.dpi':        300,
    'savefig.bbox':       'tight',
    'savefig.pad_inches': 0.05,
    # PDF/SVG 字体嵌入（必须！否则导入 Illustrator 后文字变曲线）
    'pdf.fonttype':       42,   # TrueType 嵌入，AI 可编辑文本
    'svg.fonttype':       'none',  # SVG 保留字符串，不转路径
})
```

**可选：LaTeX 渲染引擎（公式必须专业时开启）**

> 前提：系统已安装 TeX Live / MiKTeX。普通字符标注无需开启，仅在需要 $\mu$、$\pm$、$R^2$ 等数学符号时使用。

```python
# 开启后公式粗细与正文匹配，远优于默认 mathtext
mpl.rcParams.update({
    'text.usetex':     True,
    'font.family':     'serif',
    'text.latex.preamble': r'\usepackage{amsmath}\usepackage{helvet}\renewcommand{\familydefault}{\sfdefault}',
})

# 示例：坐标轴标签里写 LaTeX
ax.set_xlabel(r'Concentration ($\mu$mol·L$^{-1}$)')
ax.set_ylabel(r'$\Delta F / F_0$')

# 不想装 TeX 的替代方案：Matplotlib 内置 mathtext 已足够发图
# ax.set_xlabel(r'Concentration ($\mu$mol·L$^{-1}$)')  # 不需要 usetex=True
```

### 原则三：De-clutter（去冗余）
- 使用 `sns.despine()` 移除上/右边框
- 刻度线朝内（Nature 主流）：`ax.tick_params(direction='in', which='both', width=0.5, length=3)`
- 关闭不必要网格，或只用极淡灰色单向网格
- 图例无边框：`legend(frameon=False)`

### 原则四：子图标签用小写
Nature 要求多子图左上角标注 **a, b, c**（小写加粗），不是大写：
```python
import string
for n, ax in enumerate(axes.flat):
    ax.text(-0.15, 1.10, string.ascii_lowercase[n],
            transform=ax.transAxes, size=9, weight='bold', va='top')
```

---

## Instructions

### 1. 色彩管理

**感知均匀色阶（连续数据）**
```python
import seaborn as sns
import matplotlib.pyplot as plt

# 推荐：viridis / plasma / magma / cividis（色觉障碍友好，黑白打印可读）
cmap = 'viridis'

# 发散型（有中性点，如正负偏差）
cmap_div = 'RdBu_r'
```

**离散分类配色（色盲友好）**
```python
# 最多 8 色，符合 WCAG 无障碍标准
colors = sns.color_palette("colorblind", n_colors=8)

# Nature/Science 经典蓝红双色
nature_colors = ['#2166AC', '#D6604D']

# 自定义 HEX 调色板
custom_palette = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
```

**莫兰迪色系（Morandi / 低饱和度，Nature 首选风格）**
```python
# 莫兰迪调色板：低饱和、柔和、灰调中性色
morandi_palette = [
    '#7B9EA6',  # 雾蓝
    '#C4956A',  # 驼棕
    '#9BB494',  # 灰绿
    '#B8869B',  # 藕紫
    '#D4B896',  # 沙杏
    '#8899B4',  # 石蓝
    '#C4A882',  # 麦色
    '#A0948C',  # 暖灰
]

# 暖色调机制示意图（Graphical Abstract 常用）
warm_scheme = {
    'primary':    '#C4956A',   # 主角/核心元素
    'secondary':  '#D4B896',   # 辅助元素
    'accent':     '#7B9EA6',   # 强调/对比
    'background': '#F5F0EA',   # 图底色
    'arrow':      '#6B6156',   # 箭头/连线
}

# 禁止使用的高饱和颜色（会被审稿人/编辑挑剔）
# 避免：'#FF0000', '#00FF00', '#0000FF', '#FFFF00'
# 替代：降低饱和度后的同色相版本
def desaturate_hex(hex_color, factor=0.5):
    """将 HEX 颜色降低饱和度（factor=0 为完全灰，1 为原色）"""
    import colorsys
    h = hex_color.lstrip('#')
    r, g, b = tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))
    hh, s, v = colorsys.rgb_to_hsv(r, g, b)
    r2, g2, b2 = colorsys.hsv_to_rgb(hh, s * factor, v)
    return '#{:02X}{:02X}{:02X}'.format(int(r2*255), int(g2*255), int(b2*255))
```

**透明度处理重叠数据**
```python
# 大量数据点时使用透明度揭示密度
ax.scatter(x, y, alpha=0.3, s=10, color=morandi_palette[0])
```

**Palettable — 专业色彩库（CartoColor / ColorBrewer）**
```python
# pip install palettable
from palettable.cartocolors.qualitative import Safe_6       # 色盲友好 6 色
from palettable.colorbrewer.diverging import RdYlBu_8       # 发散 8 色

colors_safe = Safe_6.mpl_colors          # 可直接传给 color=
cmap_rdb    = RdYlBu_8.get_mpl_colormap()  # 连续色带

# 其他推荐
# palettable.scientific.sequential.Batlow_8  — 最新感知均匀色带
# palettable.cmocean.sequential.Thermal_8    — 海洋气象专用
```

**Crameri 科学色带（cmcrameri，顶刊新标准）**

> Nature 近年明确反对 jet/rainbow，viridis 已成"人人都用"。Crameri 色带是知觉均匀 + 色盲友好 + 黑白打印可读的三合一方案。

```python
# pip install cmcrameri
import cmcrameri.cm as cmc

# 全能连续型（最推荐，替代 viridis）
cmap_batlow  = cmc.batlow      # 深蓝→绿→黄→橙，黑白打印层次清晰

# 发散型（替代 RdBu，更柔和）
cmap_roma    = cmc.roma        # 蓝→白→红，中性点准确
cmap_vik     = cmc.vik         # 冷暖对称，海洋/气候常用

# 分类型（替代 tab10）
cmap_romaO   = cmc.romaO       # 循环型，适合周期数据（风向、相位）

# 使用示例
im = ax.imshow(data, cmap=cmc.batlow, vmin=0, vmax=1)
sc = ax.scatter(x, y, c=z, cmap=cmc.roma, vmin=-1, vmax=1)
fig.colorbar(im, ax=ax, shrink=0.75, label='Value')
```

---

### 2. 版式布局

**单图标准模板**
```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

fig, ax = plt.subplots(figsize=(3.5, 2.8))

# ... 绘图代码 ...

sns.despine(ax=ax)
ax.tick_params(direction='in', which='both', length=3, width=0.5)
plt.tight_layout()
plt.savefig('fig1.pdf')   # 矢量格式首选
```

**非对称多子图（subplot_mosaic）**
```python
import string

fig = plt.figure(figsize=(7.0, 5.0))
mosaic = """
abb
acc
"""
axes = fig.subplot_mosaic(mosaic)
# axes['a'] 左侧大图，axes['b'] 右上，axes['c'] 右下

# 子图编号：Nature 规范为小写加粗 a/b/c
for label, ax in axes.items():
    ax.text(-0.15, 1.10, label, transform=ax.transAxes,
            fontweight='bold', fontsize=9, va='top')
```

**非对称多子图（GridSpec + width_ratios）**
```python
fig = plt.figure(figsize=(7.0, 4.5))
gs = fig.add_gridspec(2, 2,
                      width_ratios=[2, 1],    # 左列宽是右列的 2 倍
                      height_ratios=[1, 1],
                      hspace=0.35, wspace=0.3)

ax_a = fig.add_subplot(gs[0, :])   # 第一行整行
ax_b = fig.add_subplot(gs[1, 0])   # 第二行左
ax_c = fig.add_subplot(gs[1, 1])   # 第二行右

# 自动添加小写 a/b/c 标签
for n, ax in enumerate([ax_a, ax_b, ax_c]):
    ax.text(-0.15, 1.10, string.ascii_lowercase[n],
            transform=ax.transAxes, fontsize=9, fontweight='bold', va='top')
```

**局部放大图（Inset Plot）**

大范围数据 + 局部细节同时展示，Nature 常见于时序/光谱/相图：

```python
from mpl_toolkits.axes_grid1.inset_locator import inset_axes, mark_inset

fig, ax = plt.subplots(figsize=(3.5, 2.8))

# 主图数据
x = np.linspace(0, 10, 300)
y = np.sin(x) * np.exp(-x * 0.15)
ax.plot(x, y, color='#2166AC', lw=1)
ax.set_xlabel('Time (s)')
ax.set_ylabel('Amplitude')

# 创建嵌入子图（右上角，30% × 30%）
ax_ins = inset_axes(ax, width='35%', height='35%', loc='upper right', borderpad=1)
# 只显示局部范围
x_zoom, y_zoom = x[(x >= 0) & (x <= 2)], y[(x >= 0) & (x <= 2)]
ax_ins.plot(x_zoom, y_zoom, color='#2166AC', lw=0.8)
ax_ins.tick_params(labelsize=5, direction='in', which='both', width=0.4, length=2)
ax_ins.set_xlim(0, 2)

# 标注放大区域（连接线）
mark_inset(ax, ax_ins, loc1=2, loc2=4, fc='none', ec='#888888', lw=0.5)

sns.despine(ax=ax)
sns.despine(ax=ax_ins)
ax.tick_params(direction='in', which='both', length=3, width=0.5)
plt.tight_layout()
plt.savefig('fig_inset.pdf')
```

---

### 3. 折线图（带误差棒）

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.rcParams.update({
    'font.family': 'sans-serif', 'font.size': 8,
    'axes.labelsize': 8, 'xtick.labelsize': 7, 'ytick.labelsize': 7,
    'legend.fontsize': 7, 'axes.linewidth': 0.8, 'figure.dpi': 300
})

np.random.seed(42)
x = np.arange(1, 11)
groups = {
    'Control': 2 + 0.1 * x + np.random.normal(0, 0.15, 10),
    'Group A':  2 + 0.4 * x + np.random.normal(0, 0.20, 10),
    'Group B':  2 + 0.8 * x + np.random.normal(0, 0.30, 10),
}
sems = {k: np.random.uniform(0.08, 0.25, 10) for k in groups}

colors  = sns.color_palette("colorblind", 3)
markers = ['o', 's', '^']

fig, ax = plt.subplots(figsize=(3.5, 2.8))
for i, (label, y) in enumerate(groups.items()):
    ax.errorbar(x, y, yerr=sems[label], label=label,
                color=colors[i], marker=markers[i],
                markersize=4, capsize=2, elinewidth=0.8, lw=1)

ax.set_xlabel('Time (Days)')
ax.set_ylabel('Amplitude (a.u.)')
ax.set_title('Experimental Dynamics', fontweight='bold', pad=8)
ax.legend(frameon=False, loc='upper left')
sns.despine(ax=ax)
ax.tick_params(direction='in', which='both', length=3, width=0.5)
plt.tight_layout()
plt.savefig('fig_line.pdf')
```

---

### 4. 散点图（带统计拟合）

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

fig, ax = plt.subplots(figsize=(3.5, 3.0))

np.random.seed(0)
x = np.random.normal(5, 1.5, 80)
y = 1.2 * x + np.random.normal(0, 1, 80)

# 散点（alpha 处理重叠）
ax.scatter(x, y, s=18, color='#2166AC', alpha=0.5, linewidths=0, zorder=2)

# 线性回归 + 95% CI 阴影
slope, intercept, r, p, _ = stats.linregress(x, y)
x_fit = np.linspace(x.min(), x.max(), 200)
y_fit = slope * x_fit + intercept

# 置信区间（bootstrap 近似）
n  = len(x)
se = np.std(y - (slope * x + intercept)) / np.sqrt(n)
ci = 1.96 * se * np.sqrt(1/n + (x_fit - x.mean())**2 / np.sum((x - x.mean())**2))

ax.plot(x_fit, y_fit, color='#D6604D', lw=1.2, zorder=3)
ax.fill_between(x_fit, y_fit - ci, y_fit + ci, color='#D6604D', alpha=0.15, zorder=1)

ax.text(0.05, 0.93, f'r = {r:.2f}, p {"< 0.001" if p < 0.001 else f"= {p:.3f}"}',
        transform=ax.transAxes, fontsize=7, va='top')
ax.set_xlabel('Variable X')
ax.set_ylabel('Variable Y')
sns.despine(ax=ax)
ax.tick_params(direction='in', which='both', length=3, width=0.5)
plt.tight_layout()
plt.savefig('fig_scatter.pdf')
```

---

### 5. 分组柱状图（带显著性标注）

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def add_significance(ax, x1, x2, y, h, text):
    """在 x1 和 x2 之间画显著性括号"""
    ax.plot([x1, x1, x2, x2], [y, y+h, y+h, y], lw=0.8, color='k')
    ax.text((x1+x2)/2, y+h*1.1, text, ha='center', va='bottom', fontsize=7)

fig, ax = plt.subplots(figsize=(3.5, 2.8))
categories = ['Ctrl', 'Drug A', 'Drug B', 'Drug C']
means  = [1.0, 1.8, 2.5, 1.4]
errors = [0.12, 0.18, 0.22, 0.15]
colors = sns.color_palette("colorblind", 4)

bars = ax.bar(categories, means, yerr=errors, capsize=3,
              color=colors, width=0.55, edgecolor='k', linewidth=0.6,
              error_kw=dict(elinewidth=0.8, capthick=0.8))

# 显著性标注
add_significance(ax, 0, 2, max(means)+max(errors)+0.05, 0.08, '***')
add_significance(ax, 1, 2, max(means)+max(errors)+0.30, 0.08, '*')

ax.set_ylabel('Relative Expression')
ax.set_ylim(0, max(means) + max(errors) + 0.7)
sns.despine(ax=ax)
ax.tick_params(direction='in', which='both', length=3, width=0.5)
plt.tight_layout()
plt.savefig('fig_bar.pdf')
```

**自动显著性标注（statannotations，推荐）**

比手写括号更稳健，自动计算 t-test / Mann-Whitney / ANOVA：

```python
# pip install statannotations
from statannotations.Annotator import Annotator

fig, ax = plt.subplots(figsize=(3.5, 2.8))
order = ['Ctrl', 'Drug A', 'Drug B', 'Drug C']
sns.barplot(data=df, x='group', y='value', order=order,
            palette=sns.color_palette("colorblind", 4), ax=ax, capsize=0.1)

pairs = [('Ctrl', 'Drug A'), ('Ctrl', 'Drug B')]
annotator = Annotator(ax, pairs, data=df, x='group', y='value', order=order)
annotator.configure(test='Mann-Whitney', text_format='star', loc='outside')
annotator.apply_and_annotate()

sns.despine(ax=ax)
ax.tick_params(direction='in', which='both', length=3, width=0.5)
plt.tight_layout()
```

---

### 6. 箱线图 / 雨云图（Raincloud Plot）

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
n = 60
data = {
    'Control': np.random.normal(5.0, 0.8, n),
    'Treated': np.random.normal(6.5, 1.1, n),
}

fig, ax = plt.subplots(figsize=(3.5, 3.0))
colors = sns.color_palette("colorblind", 2)
offsets = [0, 1]

for i, (label, vals) in enumerate(data.items()):
    x = offsets[i]
    # KDE（云）
    from scipy.stats import gaussian_kde
    kde  = gaussian_kde(vals, bw_method=0.4)
    y_range = np.linspace(vals.min(), vals.max(), 200)
    kde_vals = kde(y_range) * 0.35      # 缩放宽度
    ax.fill_betweenx(y_range, x - kde_vals, x,
                     alpha=0.5, color=colors[i], linewidth=0)

    # 箱线图（不显示离群点）
    bp = ax.boxplot(vals, positions=[x + 0.15], widths=0.12,
                    showfliers=False, patch_artist=True,
                    medianprops=dict(color='k', linewidth=1.2),
                    boxprops=dict(facecolor=colors[i], alpha=0.7, linewidth=0.8),
                    whiskerprops=dict(linewidth=0.8),
                    capprops=dict(linewidth=0.8))

    # 抖动散点（雨）
    jitter = np.random.uniform(-0.04, 0.04, n)
    ax.scatter(x + 0.35 + jitter, vals, s=8, color=colors[i],
               alpha=0.5, linewidths=0, zorder=3)

    ax.text(x, vals.min() - 0.4, label, ha='center', fontsize=7)

ax.set_xticks([])
ax.set_ylabel('Measurement (unit)')
sns.despine(ax=ax, bottom=True)
ax.tick_params(direction='in', which='both', length=3, width=0.5)
plt.tight_layout()
plt.savefig('fig_raincloud.pdf')
```

**PtitPrince — 一行代码的雨云图（推荐）**

> Nature 越来越不鼓励纯柱状图+误差棒（隐藏分布），PtitPrince 同时展示 KDE/散点/箱线，信息密度极高。

```python
# pip install ptitprince
import ptitprince as pt
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(3.5, 3.0))

pt.RainCloud(x='group', y='value', data=df,
             palette=sns.color_palette("colorblind", 2),
             bw=0.3,           # KDE 带宽
             width_viol=0.5,   # 小提琴宽度
             ax=ax,
             orient='v',       # 竖向（Nature 偏好）
             alpha=0.6,
             dodge=True,
             pointplot=False)

sns.despine(ax=ax)
ax.tick_params(direction='in', which='both', length=3, width=0.5)
plt.tight_layout()
plt.savefig('fig_raincloud_ptitprince.pdf')
```

---

### 7. 热力图（相关性矩阵）

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

np.random.seed(0)
n_vars = 8
labels = [f'Gene {i+1}' for i in range(n_vars)]
data   = pd.DataFrame(np.random.randn(50, n_vars), columns=labels)
corr   = data.corr()

fig, ax = plt.subplots(figsize=(3.8, 3.2))
mask = np.triu(np.ones_like(corr, dtype=bool))   # 只显示下三角

sns.heatmap(corr, mask=mask, ax=ax,
            cmap='RdBu_r', vmin=-1, vmax=1, center=0,
            annot=True, fmt='.2f', annot_kws={'size': 5.5},
            linewidths=0.4, linecolor='white',
            cbar_kws={'shrink': 0.75, 'label': "Pearson r"})

ax.set_title('Correlation Matrix', fontweight='bold', pad=8)
plt.tight_layout()
plt.savefig('fig_heatmap.pdf')
```

---

### 8. 平滑时序图（移动平均 + 阴影置信带）

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def moving_stats(arr, window=10):
    """滑动平均和标准误"""
    n   = len(arr)
    mu  = np.convolve(arr, np.ones(window)/window, mode='valid')
    # 对齐 x 轴中心
    pad = window // 2
    return np.arange(pad, n - window + pad + 1), mu

np.random.seed(7)
t   = np.arange(200)
raw = np.sin(t * 0.08) * 3 + np.random.normal(0, 1.2, 200)

x_smooth, y_smooth = moving_stats(raw, 20)

fig, ax = plt.subplots(figsize=(5.0, 2.5))
ax.plot(t, raw, color='#AAAAAA', lw=0.6, alpha=0.7, label='Raw')
ax.plot(x_smooth, y_smooth, color='#1f77b4', lw=1.5, label='Moving Avg (n=20)')

# SEM 阴影带
sem = np.std(raw) / np.sqrt(20)
ax.fill_between(x_smooth, y_smooth - sem, y_smooth + sem,
                color='#1f77b4', alpha=0.2)

ax.set_xlabel('Time (frames)')
ax.set_ylabel('Signal (a.u.)')
ax.legend(frameon=False)
sns.despine(ax=ax)
ax.tick_params(direction='in', which='both', length=3, width=0.5)
plt.tight_layout()
plt.savefig('fig_timeseries.pdf')
```

---

### 9. 断裂坐标轴（Broken Axis）

当数据存在量级悬殊的离群值，或两组数值相差数倍时使用。避免小数据被压缩成一条线。

```python
# pip install brokenaxes
import numpy as np
import matplotlib.pyplot as plt
from brokenaxes import brokenaxes

# 两段 y 轴范围：0-5 和 80-100（中间断开）
fig = plt.figure(figsize=(3.5, 3.0))
bax = brokenaxes(ylims=((0, 5), (80, 100)),
                 hspace=0.08,          # 断裂间隙高度
                 despine=True,
                 diag_color='k',       # "//" 折断符颜色
                 d=0.008)              # "//" 斜线长度

np.random.seed(0)
x = np.arange(1, 6)
bax.bar(x, [1.2, 2.5, 3.1, 1.8, 4.0],
        color='#7B9EA6', width=0.5, edgecolor='k', linewidth=0.6)
bax.bar(x, [0, 0, 0, 85, 92],
        color='#C4956A', width=0.5, edgecolor='k', linewidth=0.6)

bax.set_xlabel('Group')
bax.set_ylabel('Value')
plt.savefig('fig_broken.pdf')
```

---

### 11. 网络图（Network Diagram）

```python
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

# 莫兰迪配色
node_colors = {
    'hub':      '#7B9EA6',   # 核心节点：雾蓝
    'normal':   '#D4B896',   # 普通节点：沙杏
    'highlight':'#B8869B',   # 高亮节点：藕紫
}
edge_color  = '#BCBCBC'      # 边：浅灰

np.random.seed(42)
G = nx.barabasi_albert_graph(30, 2)

# 按度数分配节点大小和颜色
degrees  = dict(G.degree())
max_deg  = max(degrees.values())
sizes    = [200 + 600 * (d / max_deg) for d in degrees.values()]
colors   = [node_colors['hub'] if d >= max_deg * 0.6
            else node_colors['normal'] for d in degrees.values()]

fig, ax = plt.subplots(figsize=(3.5, 3.5))
pos = nx.spring_layout(G, seed=42, k=0.6)

nx.draw_networkx_edges(G, pos, ax=ax,
                       edge_color=edge_color, width=0.6, alpha=0.7)
nx.draw_networkx_nodes(G, pos, ax=ax,
                       node_size=sizes, node_color=colors,
                       linewidths=0.5, edgecolors='white')

ax.set_axis_off()
plt.tight_layout()
plt.savefig('fig_network.pdf')
```

---

### 12. 机制示意图 / Graphical Abstract

机制图不依赖真实数据，重在**视觉叙事**，用 Matplotlib 的 patches 和 FancyArrowPatch 组合绘制：

```python
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

# 暖色调方案（机制图常用）
C = {
    'bg':      '#F5F0EA',   # 图底色
    'box1':    '#C4956A',   # 步骤框1
    'box2':    '#9BB494',   # 步骤框2
    'box3':    '#7B9EA6',   # 步骤框3
    'arrow':   '#6B6156',   # 箭头
    'text':    '#2C2C2C',   # 正文字
    'label':   '#FFFFFF',   # 框内白字
}

fig, ax = plt.subplots(figsize=(7.0, 2.5))
fig.patch.set_facecolor(C['bg'])
ax.set_facecolor(C['bg'])
ax.set_xlim(0, 10); ax.set_ylim(0, 3)
ax.set_axis_off()

def draw_step(ax, x, y, w, h, color, title, subtitle):
    box = FancyBboxPatch((x, y), w, h,
                         boxstyle="round,pad=0.08",
                         facecolor=color, edgecolor='none', zorder=2)
    ax.add_patch(box)
    ax.text(x + w/2, y + h*0.62, title,
            ha='center', va='center', fontsize=8,
            fontweight='bold', color=C['label'], zorder=3)
    ax.text(x + w/2, y + h*0.28, subtitle,
            ha='center', va='center', fontsize=6.5,
            color=C['label'], alpha=0.9, zorder=3)

def draw_arrow(ax, x1, x2, y):
    ax.annotate('', xy=(x2, y), xytext=(x1, y),
                arrowprops=dict(arrowstyle='->', color=C['arrow'],
                                lw=1.2, mutation_scale=12))

steps = [
    (0.3, 0.6, 2.6, 1.8, C['box1'], 'Step 1', 'Sample Preparation'),
    (3.4, 0.6, 2.6, 1.8, C['box2'], 'Step 2', 'Data Acquisition'),
    (6.5, 0.6, 2.6, 1.8, C['box3'], 'Step 3', 'Analysis & Output'),
]
for args in steps:
    draw_step(ax, *args)

# 箭头连接各步骤
draw_arrow(ax, 2.96, 3.4, 1.5)
draw_arrow(ax, 6.06, 6.5, 1.5)

plt.tight_layout(pad=0)
plt.savefig('fig_graphical_abstract.pdf', facecolor=C['bg'])
```

**机制图设计原则：**
- 元素数量控制在 3–5 个步骤/模块，避免信息过载
- 用箭头方向表达逻辑流向（左→右 或 顺时针）
- 核心元素用较深莫兰迪色，辅助元素用浅色/灰色
- 不添加多余边框和阴影，保持"呼吸感"
- 图底色推荐 `#F5F0EA`（暖白）或 `#FFFFFF`（纯白）

---

### 13. 交互预览与三维渲染

**Plotly — 正式投稿前的交互草稿**

```python
# pip install plotly
import plotly.express as px
import plotly.graph_objects as go

# 快速交互式散点（随意旋转/缩放找最佳视角）
fig = px.scatter(df, x='x', y='y', color='group',
                 color_discrete_sequence=px.colors.qualitative.Safe)
fig.show()   # 在浏览器中打开，确认视角后再回 Matplotlib 写静态代码

# 三维交互预览
fig3d = px.scatter_3d(df, x='x', y='y', z='z', color='group')
fig3d.show()
```

**PyVista — 材料/结构/流体三维渲染**

```python
# pip install pyvista
import pyvista as pv

# 适用场景：应力场、流体可视化、地质层序、纳米结构
mesh = pv.read('structure.vtk')
plotter = pv.Plotter(off_screen=True)
plotter.add_mesh(mesh, cmap='batlow', show_edges=False)
plotter.camera_position = 'iso'
plotter.screenshot('fig_3d.png', return_img=False)   # 导出高清截图
```

> 封面级三维图（如细胞/分子阵列）推荐 **Blender + Python bpy**，用脚本批量生成场景后渲染，可输出照片级质感。

---

### 14. 导出最佳实践

```python
# 矢量格式（投稿首选，无限缩放；pdf.fonttype=42 已在 rcParams 全局设置）
fig.savefig('figure1.pdf',  bbox_inches='tight', pad_inches=0.05)
fig.savefig('figure1.svg',  bbox_inches='tight')

# 高分辨率位图（部分期刊要求 TIFF 600dpi）
fig.savefig('figure1.tiff', dpi=600, bbox_inches='tight')
fig.savefig('figure1.png',  dpi=300, bbox_inches='tight')

# 投稿前检查清单
# □ pdf.fonttype=42（文字可在 Illustrator 编辑）
# □ figsize 符合期刊版心（单栏 3.5in / 双栏 7.0in）
# □ 所有字号 ≥ 7pt（缩版后可读）
# □ 色带通过色盲模拟（coblis.com 在线测试）
# □ 黑白打印仍可区分各组（亮度梯度足够）
```

---

## Color Reference

| 场景 | 推荐配色 | 代码 |
|------|---------|------|
| 分类数据（≤8色）| 色盲友好 | `sns.color_palette("colorblind")` |
| 连续单向数据（顶刊新标准）| Crameri batlow | `cmc.batlow` |
| 连续单向数据（通用）| viridis / plasma | `cmap='viridis'` |
| 发散数据（顶刊新标准）| Crameri roma | `cmc.roma` |
| 发散数据（通用）| RdBu / coolwarm | `cmap='RdBu_r'` |
| 双组对比 | Nature 蓝/红 | `['#2166AC', '#D6604D']` |
| 多组对比（低饱和）| 莫兰迪调色板 | `morandi_palette`（见色彩管理节）|
| 多组对比（专业库）| CartoColor Safe | `Safe_6.mpl_colors`（palettable）|
| 机制示意图 | 暖色莫兰迪 | `warm_scheme`（见色彩管理节）|
| 网络图节点 | 冷色莫兰迪 | `'#7B9EA6'` / `'#D4B896'` |
| 周期/相位数据 | Crameri romaO | `cmc.romaO` |
| 灰阶打印可读 | 灰阶渐变 | `cmap='gray'` |

## Typography Reference

| 元素 | 尺寸 | 说明 |
|------|------|------|
| 轴标签 | 8 pt | `axes.labelsize` |
| 刻度标签 | 7 pt | `xtick.labelsize` |
| 图例 | 7 pt | `legend.fontsize` |
| 标题 | 9 pt | `axes.titlesize` |
| 显著性符号 | 7-8 pt | 手动 `ax.text()` |
| 子图编号 A/B/C | 9 pt bold | `fontweight='bold'` |
