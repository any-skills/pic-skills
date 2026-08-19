# 散点图(带统计拟合)

> 相关性分析,显示 r 值和 p 值。先执行 [setup.md](setup.md) 的全局配置。

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

fig, ax = plt.subplots(figsize=(3.5, 3.0))

np.random.seed(0)
x = np.random.normal(5, 1.5, 80)
y = 1.2 * x + np.random.normal(0, 1, 80)

# 散点(alpha 处理重叠)
ax.scatter(x, y, s=18, color='#2166AC', alpha=0.5, linewidths=0, zorder=2)

# 线性回归 + 95% CI 阴影
slope, intercept, r, p, _ = stats.linregress(x, y)
x_fit = np.linspace(x.min(), x.max(), 200)
y_fit = slope * x_fit + intercept

# 置信区间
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

**要点**
- 数据点重叠严重时用 `alpha` 或 hexbin/2D 密度图
- r、p 值直接标在图内左上角,别只写在图注里
- 回归线颜色与散点对比(蓝点配红线)
