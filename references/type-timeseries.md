# 平滑时序图(移动平均 + 阴影置信带)

> 神经/生理信号,移动平均 + 置信带。先执行 [setup.md](setup.md) 的全局配置。

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def moving_stats(arr, window=10):
    """滑动平均和标准误"""
    n   = len(arr)
    mu  = np.convolve(arr, np.ones(window)/window, mode='valid')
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

**要点**
- 原始信号用浅灰细线(`#AAAAAA`, lw=0.6)作背景,平滑曲线用彩色粗线突出
- 阴影置信带 `alpha=0.2`,不遮挡主曲线
- 宽高比拉长(如 5.0×2.5)更符合时序数据的阅读习惯
