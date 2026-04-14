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
    # 线条
    'axes.linewidth':     0.8,
    'xtick.major.width':  0.8,
    'ytick.major.width':  0.8,
    'lines.linewidth':    1.0,
    # 分辨率
    'figure.dpi':         300,
    'savefig.dpi':        300,
    'savefig.bbox':       'tight',
    'savefig.pad_inches': 0.05,
})
```

### 原则三：De-clutter（去冗余）
- 使用 `sns.despine()` 移除上/右边框
- 刻度线朝外：`ax.tick_params(direction='out', length=3, width=0.8)`
- 关闭不必要网格，或只用极淡灰色单向网格
- 图例无边框：`legend(frameon=False)`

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

**透明度处理重叠数据**
```python
# 大量数据点时使用透明度揭示密度
ax.scatter(x, y, alpha=0.3, s=10, color=colors[0])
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
ax.tick_params(direction='out', length=3, width=0.8)
plt.tight_layout()
plt.savefig('fig1.pdf')   # 矢量格式首选
```

**非对称多子图（GridSpec）**
```python
fig = plt.figure(figsize=(7.0, 5.0))
mosaic = """
ABB
ACC
"""
axes = fig.subplot_mosaic(mosaic)
# axes['A'] 左侧大图，axes['B'] 右上，axes['C'] 右下

# 子图编号（A/B/C 标签）
for label, ax in axes.items():
    ax.text(-0.15, 1.05, label, transform=ax.transAxes,
            fontweight='bold', fontsize=9, va='top')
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
ax.tick_params(direction='out', length=3, width=0.8)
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
ax.tick_params(direction='out', length=3, width=0.8)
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
ax.tick_params(direction='out', length=3, width=0.8)
plt.tight_layout()
plt.savefig('fig_bar.pdf')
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
ax.tick_params(direction='out', length=3, width=0.8)
plt.tight_layout()
plt.savefig('fig_raincloud.pdf')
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
ax.tick_params(direction='out', length=3, width=0.8)
plt.tight_layout()
plt.savefig('fig_timeseries.pdf')
```

---

### 9. 导出最佳实践

```python
# 矢量格式（投稿首选，无限缩放）
fig.savefig('figure1.pdf',  bbox_inches='tight', pad_inches=0.05)
fig.savefig('figure1.svg',  bbox_inches='tight')

# 高分辨率位图（会议/预印本备用）
fig.savefig('figure1.tiff', dpi=600, bbox_inches='tight')
fig.savefig('figure1.png',  dpi=300, bbox_inches='tight')
```

---

## Color Reference

| 场景 | 推荐配色 | 代码 |
|------|---------|------|
| 分类数据（≤8色）| 色盲友好 | `sns.color_palette("colorblind")` |
| 连续单向数据 | viridis / plasma | `cmap='viridis'` |
| 发散数据（正负）| RdBu / coolwarm | `cmap='RdBu_r'` |
| 双组对比 | Nature 蓝/红 | `['#2166AC', '#D6604D']` |
| 多组对比 | Colorbrewer Set2 | `sns.color_palette("Set2")` |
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
