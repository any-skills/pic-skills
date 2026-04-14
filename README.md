# pic-skills

**顶刊级科研数据可视化 Claude Code Skill**

让 Claude Code 生成符合 Nature / Science / Cell 投稿标准的论文插图，一句话描述需求，直接输出可运行的 Python 代码。

---

## 特性

- **物理尺寸精确控制** — 单栏 88mm / 双栏 178mm，dpi=300 起步
- **全局排版一键配置** — 字号、线宽、边框、刻度全部符合顶刊规范
- **莫兰迪色系内置** — 低饱和度柔和配色，告别刺眼高饱和色，自动降饱和工具
- **色盲友好配色方案** — colorblind palette、viridis、RdBu_r 等感知均匀色阶
- **内置显著性标注** — `*` / `**` / `***` 括号自动绘制
- **机制示意图支持** — Graphical Abstract 专用暖色方案 + patch 组合模板
- **矢量格式导出** — 优先输出 `.pdf` / `.svg`，保障无损缩放
- **10 种常见图表模板** — 折线、散点、柱状、箱线、雨云、热力图、网络图、时序等

---

## 安装

需要先安装 [skills-cli](https://github.com/any-skills/skills-cli) 和 [Claude Code](https://claude.ai/code)。

```bash
# 从 GitHub 安装
skills-cli add mlboy/pic-skills

# 推送到当前项目
skills-cli push
```

---

## 使用方法

安装完成后，在 Claude Code 中直接用自然语言描述你的需求：

```
画一个折线图，展示三组实验数据随时间的变化趋势，要有误差棒，符合 Nature 投稿标准
```

```
帮我画一个雨云图比较对照组和实验组的数据分布
```

```
用热力图展示 8 个基因之间的相关性矩阵，只显示下三角
```

```
把这个散点图美化成顶刊风格，加上线性回归和 95% 置信区间
```

Claude 会自动应用所有规范配置，输出可直接运行的完整代码。

---

## 支持的图表类型

| 图表类型 | 适用场景 |
|---------|---------|
| 折线图（带误差棒）| 时序数据、实验组间趋势对比 |
| 散点图（带回归拟合）| 相关性分析，显示 r 值和 p 值 |
| 分组柱状图 | 多组均值对比，自动显著性标注 |
| 箱线图 / 雨云图 | 数据分布展示，同时呈现原始数据点 |
| 热力图 | 相关性矩阵、基因表达量矩阵 |
| 平滑时序图 | 神经/生理信号，移动平均 + 置信带 |
| 网络图 | 基因调控网络、蛋白互作、关联分析 |
| 机制示意图 / Graphical Abstract | 论文开头的核心逻辑概述图 |
| 非对称多子图 | 组合图，自动添加 A/B/C 子图编号 |

---

## 输出规范速查

**画布尺寸**

```python
figsize=(3.5, 2.8)   # 单栏图 ~88mm
figsize=(7.0, 5.0)   # 双栏图 ~178mm
```

**字号**

| 元素 | 尺寸 |
|------|------|
| 轴标签 | 8 pt |
| 刻度标签 | 7 pt |
| 图例 | 7 pt |
| 标题 | 9 pt |
| 子图编号 A/B/C | 9 pt bold |

**推荐配色**

| 场景 | 配色 |
|------|------|
| 分类数据（≤8组，低饱和）| 莫兰迪调色板 `morandi_palette` |
| 分类数据（≤8组，色盲友好）| `sns.color_palette("colorblind")` |
| 机制示意图 | 暖色莫兰迪 `warm_scheme` |
| 双组对比 | `['#2166AC', '#D6604D']` |
| 连续数据 | `cmap='viridis'` |
| 发散数据 | `cmap='RdBu_r'` |

**导出格式**

```python
fig.savefig('figure1.pdf',  bbox_inches='tight')   # 投稿首选
fig.savefig('figure1.tiff', dpi=600, bbox_inches='tight')  # 部分期刊要求
fig.savefig('figure1.png',  dpi=300, bbox_inches='tight')  # 预印本/汇报
```

---

## 依赖

```bash
pip install matplotlib seaborn scipy numpy pandas
```

---

## License

MIT
