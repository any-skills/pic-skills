# 交互预览与三维渲染

> 正式投稿前的交互草稿,以及材料/结构/流体的三维渲染。
> 这些工具用于**探索视角**,确定后回 Matplotlib 写静态投稿代码。

## Plotly — 交互草稿

```python
# pip install plotly
import plotly.express as px
import plotly.graph_objects as go

# 快速交互式散点(随意旋转/缩放找最佳视角)
fig = px.scatter(df, x='x', y='y', color='group',
                 color_discrete_sequence=px.colors.qualitative.Safe)
fig.show()   # 在浏览器中打开,确认视角后再回 Matplotlib 写静态代码

# 三维交互预览
fig3d = px.scatter_3d(df, x='x', y='y', z='z', color='group')
fig3d.show()
```

## PyVista — 材料/结构/流体三维渲染

```python
# pip install pyvista
import pyvista as pv

# 适用场景:应力场、流体可视化、地质层序、纳米结构
mesh = pv.read('structure.vtk')
plotter = pv.Plotter(off_screen=True)
plotter.add_mesh(mesh, cmap='batlow', show_edges=False)
plotter.camera_position = 'iso'
plotter.screenshot('fig_3d.png', return_img=False)   # 导出高清截图
```

> 封面级三维图(如细胞/分子阵列)推荐 **Blender + Python bpy**,用脚本批量生成场景后渲染,可输出照片级质感。

**要点**
- 交互工具只用于探索,最终投稿图仍以 Matplotlib 矢量输出为准
- PyVista 用 `off_screen=True` 无头渲染,方便脚本批量出图
- 三维图仍要遵守色带规范(batlow/viridis,禁 jet)
