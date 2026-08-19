# 分组柱状图(带显著性标注)

> 多组均值对比。先执行 [setup.md](setup.md) 的全局配置。
> 注意:纯柱状图会隐藏数据分布,组内 n 较小时优先考虑 [雨云图](type-box-raincloud.md)。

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

**自动显著性标注(statannotations,推荐)**

比手写括号更稳健,自动计算 t-test / Mann-Whitney / ANOVA:

```python
# pip install statannotations
from statannotations.Annotator import Annotator
import matplotlib.pyplot as plt
import seaborn as sns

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

**要点**
- 显著性符号:`*` p<0.05,`**` p<0.01,`***` p<0.001,`ns` 不显著
- 括号从低到高错层排列,避免重叠
- 柱子加细黑边(`edgecolor='k', linewidth=0.6`)提升清晰度
