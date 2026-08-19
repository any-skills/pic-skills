# 折线图(带误差棒)

> 时序数据、实验组间趋势对比。先执行 [setup.md](setup.md) 的全局配置。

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

**要点**
- 误差棒用 SEM(标准误)而非 SD,除非明确要展示离散度
- `capsize=2` 让误差棒端帽清晰但不喧宾夺主
- marker 形状区分组别,黑白打印也能分辨
