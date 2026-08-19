# 机制示意图 / Graphical Abstract

> 论文开头的核心逻辑概述图。不依赖真实数据,重在**视觉叙事**。
> 先执行 [setup.md](setup.md) 的全局配置,用 patches + FancyArrowPatch 组合绘制。

```python
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

# 暖色调方案(机制图常用)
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

**机制图设计原则**
- 元素数量控制在 3–5 个步骤/模块,避免信息过载
- 用箭头方向表达逻辑流向(左→右 或 顺时针)
- 核心元素用较深莫兰迪色,辅助元素用浅色/灰色
- 不添加多余边框和阴影,保持"呼吸感"
- 图底色推荐 `#F5F0EA`(暖白)或 `#FFFFFF`(纯白)
