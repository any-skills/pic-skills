# 热力图(相关性矩阵)

> 相关性矩阵、基因表达量矩阵。先执行 [setup.md](setup.md) 的全局配置。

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

**要点**
- 相关性矩阵是对称的,用 `mask=np.triu(...)` 只显示下三角,去冗余
- 发散数据(相关系数有正负)必须用发散色带并 `center=0`;连续单向数据用 viridis/batlow
- `annot=True` 标数值时注意字号(5.5pt)避免溢出
- colorbar 用 `shrink` 缩短,别喧宾夺主
