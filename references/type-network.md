# 网络图(Network Diagram)

> 基因调控网络、蛋白互作、关联分析。先执行 [setup.md](setup.md) 的全局配置。

```python
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

# 莫兰迪配色
node_colors = {
    'hub':      '#7B9EA6',   # 核心节点:雾蓝
    'normal':   '#D4B896',   # 普通节点:沙杏
    'highlight':'#B8869B',   # 高亮节点:藕紫
}
edge_color  = '#BCBCBC'      # 边:浅灰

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

**要点**
- 节点大小/颜色编码度数(degree),核心 hub 节点自动突出
- 节点加白色描边(`edgecolors='white'`)在密集区分离重叠
- 布局用固定 seed 保证可复现;`k` 控制节点间距
- 边用浅灰 + 透明度,避免遮盖节点
