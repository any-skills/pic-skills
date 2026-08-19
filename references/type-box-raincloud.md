# 箱线图 / 雨云图(Raincloud Plot)

> 数据分布展示,同时呈现原始数据点。先执行 [setup.md](setup.md) 的全局配置。
> Nature 越来越不鼓励纯柱状图+误差棒(隐藏分布),雨云图信息密度更高。

## 手写雨云图(KDE + 箱线 + 抖动散点)

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import gaussian_kde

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
    # KDE(云)
    kde  = gaussian_kde(vals, bw_method=0.4)
    y_range = np.linspace(vals.min(), vals.max(), 200)
    kde_vals = kde(y_range) * 0.35      # 缩放宽度
    ax.fill_betweenx(y_range, x - kde_vals, x,
                     alpha=0.5, color=colors[i], linewidth=0)

    # 箱线图(不显示离群点)
    bp = ax.boxplot(vals, positions=[x + 0.15], widths=0.12,
                    showfliers=False, patch_artist=True,
                    medianprops=dict(color='k', linewidth=1.2),
                    boxprops=dict(facecolor=colors[i], alpha=0.7, linewidth=0.8),
                    whiskerprops=dict(linewidth=0.8),
                    capprops=dict(linewidth=0.8))

    # 抖动散点(雨)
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

## PtitPrince — 一行代码的雨云图(推荐)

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
             orient='v',       # 竖向(Nature 偏好)
             alpha=0.6,
             dodge=True,
             pointplot=False)

sns.despine(ax=ax)
ax.tick_params(direction='in', which='both', length=3, width=0.5)
plt.tight_layout()
plt.savefig('fig_raincloud_ptitprince.pdf')
```

**要点**
- 三要素:KDE 概率密度(云)+ 箱线(统计量)+ 抖动散点(原始数据,雨)
- 箱线不显示离群点(`showfliers=False`),因为原始点已全部呈现
- 竖向排布更符合 Nature 版式偏好
