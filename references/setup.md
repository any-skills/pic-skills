# 全局配置与色彩管理 (Setup & Color)

> 这是所有图表的**公共前置**。任何绘图开始前先执行本文件的全局配置,再进入具体图表模板。

## 1. 全局 rcParams(每次绘图必做)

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
    'xtick.direction':    'in',  # Nature 主流:刻度向内
    'ytick.direction':    'in',
    'lines.linewidth':    1.0,
    # 分辨率
    'figure.dpi':         300,
    'savefig.dpi':        300,
    'savefig.bbox':       'tight',
    'savefig.pad_inches': 0.05,
    # PDF/SVG 字体嵌入(必须!否则导入 Illustrator 后文字变曲线)
    'pdf.fonttype':       42,   # TrueType 嵌入,AI 可编辑文本
    'svg.fonttype':       'none',  # SVG 保留字符串,不转路径
})
```

> 需要切换到具体期刊(Nature / Science / Cell)的版心和字体规范,见 [profiles.md](profiles.md)。

**可选:LaTeX 渲染引擎(公式必须专业时开启)**

> 前提:系统已安装 TeX Live / MiKTeX。普通字符标注无需开启,仅在需要 $\mu$、$\pm$、$R^2$ 等数学符号时使用。

```python
mpl.rcParams.update({
    'text.usetex':     True,
    'font.family':     'serif',
    'text.latex.preamble': r'\usepackage{amsmath}\usepackage{helvet}\renewcommand{\familydefault}{\sfdefault}',
})
ax.set_xlabel(r'Concentration ($\mu$mol·L$^{-1}$)')
ax.set_ylabel(r'$\Delta F / F_0$')
# 不想装 TeX:Matplotlib 内置 mathtext 已足够发图(不需要 usetex=True)
```

## 2. De-clutter(去冗余)

- 使用 `sns.despine()` 移除上/右边框
- 刻度线朝内(Nature 主流):`ax.tick_params(direction='in', which='both', width=0.5, length=3)`
- 关闭不必要网格,或只用极淡灰色单向网格
- 图例无边框:`legend(frameon=False)`

## 3. 子图标签用小写

Nature 要求多子图左上角标注 **a, b, c**(小写加粗),不是大写:

```python
import string
for n, ax in enumerate(axes.flat):
    ax.text(-0.15, 1.10, string.ascii_lowercase[n],
            transform=ax.transAxes, size=9, weight='bold', va='top')
```

---

## 4. 色彩管理

**感知均匀色阶(连续数据)**
```python
import seaborn as sns
import matplotlib.pyplot as plt

# 推荐:viridis / plasma / magma / cividis(色觉障碍友好,黑白打印可读)
cmap = 'viridis'
# 发散型(有中性点,如正负偏差)
cmap_div = 'RdBu_r'
```

**离散分类配色(色盲友好)**
```python
# 最多 8 色,符合 WCAG 无障碍标准
colors = sns.color_palette("colorblind", n_colors=8)
# Nature/Science 经典蓝红双色
nature_colors = ['#2166AC', '#D6604D']
# 自定义 HEX 调色板
custom_palette = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
```

**莫兰迪色系(Morandi / 低饱和度,Nature 首选风格)**
```python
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

# 暖色调机制示意图(Graphical Abstract 常用)
warm_scheme = {
    'primary':    '#C4956A',   # 主角/核心元素
    'secondary':  '#D4B896',   # 辅助元素
    'accent':     '#7B9EA6',   # 强调/对比
    'background': '#F5F0EA',   # 图底色
    'arrow':      '#6B6156',   # 箭头/连线
}

# 禁止使用的高饱和颜色(会被审稿人/编辑挑剔)
# 避免:'#FF0000', '#00FF00', '#0000FF', '#FFFF00'
# 替代:降低饱和度后的同色相版本
def desaturate_hex(hex_color, factor=0.5):
    """将 HEX 颜色降低饱和度(factor=0 为完全灰,1 为原色)"""
    import colorsys
    h = hex_color.lstrip('#')
    r, g, b = tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))
    hh, s, v = colorsys.rgb_to_hsv(r, g, b)
    r2, g2, b2 = colorsys.hsv_to_rgb(hh, s * factor, v)
    return '#{:02X}{:02X}{:02X}'.format(int(r2*255), int(g2*255), int(b2*255))
```

**透明度处理重叠数据**
```python
ax.scatter(x, y, alpha=0.3, s=10, color=morandi_palette[0])
```

**Palettable — 专业色彩库(CartoColor / ColorBrewer)**
```python
# pip install palettable
from palettable.cartocolors.qualitative import Safe_6       # 色盲友好 6 色
from palettable.colorbrewer.diverging import RdYlBu_8       # 发散 8 色

colors_safe = Safe_6.mpl_colors          # 可直接传给 color=
cmap_rdb    = RdYlBu_8.get_mpl_colormap()  # 连续色带
# palettable.scientific.sequential.Batlow_8  — 最新感知均匀色带
# palettable.cmocean.sequential.Thermal_8    — 海洋气象专用
```

**Crameri 科学色带(cmcrameri,顶刊新标准)**

> Nature 近年明确反对 jet/rainbow,viridis 已成"人人都用"。Crameri 色带是知觉均匀 + 色盲友好 + 黑白打印可读的三合一方案。

```python
# pip install cmcrameri
import cmcrameri.cm as cmc

cmap_batlow  = cmc.batlow      # 全能连续型(最推荐,替代 viridis)
cmap_roma    = cmc.roma        # 发散型(替代 RdBu,更柔和)
cmap_vik     = cmc.vik         # 冷暖对称,海洋/气候常用
cmap_romaO   = cmc.romaO       # 循环型,适合周期数据(风向、相位)

im = ax.imshow(data, cmap=cmc.batlow, vmin=0, vmax=1)
sc = ax.scatter(x, y, c=z, cmap=cmc.roma, vmin=-1, vmax=1)
fig.colorbar(im, ax=ax, shrink=0.75, label='Value')
```

---

## 5. 版式布局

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

**非对称多子图(subplot_mosaic)**
```python
import string

fig = plt.figure(figsize=(7.0, 5.0))
mosaic = """
abb
acc
"""
axes = fig.subplot_mosaic(mosaic)
# axes['a'] 左侧大图,axes['b'] 右上,axes['c'] 右下
for label, ax in axes.items():
    ax.text(-0.15, 1.10, label, transform=ax.transAxes,
            fontweight='bold', fontsize=9, va='top')
```

**非对称多子图(GridSpec + width_ratios)**
```python
fig = plt.figure(figsize=(7.0, 4.5))
gs = fig.add_gridspec(2, 2,
                      width_ratios=[2, 1],
                      height_ratios=[1, 1],
                      hspace=0.35, wspace=0.3)
ax_a = fig.add_subplot(gs[0, :])   # 第一行整行
ax_b = fig.add_subplot(gs[1, 0])
ax_c = fig.add_subplot(gs[1, 1])
for n, ax in enumerate([ax_a, ax_b, ax_c]):
    ax.text(-0.15, 1.10, string.ascii_lowercase[n],
            transform=ax.transAxes, fontsize=9, fontweight='bold', va='top')
```

**局部放大图(Inset Plot)**

大范围数据 + 局部细节同时展示,Nature 常见于时序/光谱/相图:

```python
from mpl_toolkits.axes_grid1.inset_locator import inset_axes, mark_inset
import numpy as np

fig, ax = plt.subplots(figsize=(3.5, 2.8))
x = np.linspace(0, 10, 300)
y = np.sin(x) * np.exp(-x * 0.15)
ax.plot(x, y, color='#2166AC', lw=1)
ax.set_xlabel('Time (s)')
ax.set_ylabel('Amplitude')

ax_ins = inset_axes(ax, width='35%', height='35%', loc='upper right', borderpad=1)
x_zoom, y_zoom = x[(x >= 0) & (x <= 2)], y[(x >= 0) & (x <= 2)]
ax_ins.plot(x_zoom, y_zoom, color='#2166AC', lw=0.8)
ax_ins.tick_params(labelsize=5, direction='in', which='both', width=0.4, length=2)
ax_ins.set_xlim(0, 2)
mark_inset(ax, ax_ins, loc1=2, loc2=4, fc='none', ec='#888888', lw=0.5)

sns.despine(ax=ax)
sns.despine(ax=ax_ins)
ax.tick_params(direction='in', which='both', length=3, width=0.5)
plt.tight_layout()
plt.savefig('fig_inset.pdf')
```
