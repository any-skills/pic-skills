# 图表选型指南

> 画图前先回答两个问题:**该不该画?** 和 **画哪种?**

## 一、何时不该画图(先自问)

在写任何绘图代码前,先反问:

- **一句话能说清吗?** "A 组比 B 组高 20%(p<0.01)" 一句话就够,不必为两个数字画柱状图。
- **读者能从图里学到比一段文字更多的东西吗?** 若不能,用文字或表格。
- **是精确数值对比吗?** 需要读者读出精确值(如基准测试表、样本量)→ 用**表格**,不是图。
- **只有 2–3 个数据点?** 通常表格或行内文字更诚实,柱状图会放大微小差异。
- **图是为了"看起来有干货"?** 那就是装饰,删掉。

> 原则:图表是为了揭示**模式、分布、关系或趋势**——数据点多到文字讲不清时才画图。

## 二、按数据意图选型

先确定你要表达的**统计意图**,再选图表类型:

| 意图 | 你在问什么 | 首选图表 | 参考文件 |
|------|-----------|---------|---------|
| **趋势 (Trend)** | 随时间/连续变量如何变化? | 折线图、平滑时序图 | [type-line](type-line.md) / [type-timeseries](type-timeseries.md) |
| **关系 (Relationship)** | 两个变量是否相关? | 散点图 + 回归 | [type-scatter](type-scatter.md) |
| **分布 (Distribution)** | 数据如何散布?形状如何? | 雨云图、箱线图、直方图 | [type-box-raincloud](type-box-raincloud.md) |
| **对比 (Comparison)** | 各组均值/量级谁大谁小? | 分组柱状图(+显著性) | [type-bar](type-bar.md) |
| **相关矩阵 (Matrix)** | 多变量两两关系 / 表达量矩阵? | 热力图 | [type-heatmap](type-heatmap.md) |
| **关联结构 (Network)** | 谁和谁相连?谁是核心? | 网络图 | [type-network](type-network.md) |
| **机制/流程 (Narrative)** | 讲清楚一套逻辑或流程? | 机制示意图 / Graphical Abstract | [type-mechanism](type-mechanism.md) |
| **量级悬殊** | 数据跨越多个数量级? | 对数轴,或断裂坐标轴 | [type-broken-axis](type-broken-axis.md) |
| **探索视角 / 3D** | 找最佳观察角度、三维结构? | Plotly / PyVista(仅草稿) | [type-3d-interactive](type-3d-interactive.md) |

## 三、常见反模式(避免)

| 反模式 | 问题 | 改用 |
|--------|------|------|
| 纯柱状图 + 误差棒展示分布 | 隐藏了真实分布和样本量 | 雨云图 / 箱线图叠加散点 |
| 饼图比较多个类别 | 人眼难以比较扇形角度 | 柱状图或点图 |
| 双 y 轴强行对比 | 比例可任意操纵,易误导 | 拆成两个子图 |
| jet / rainbow 色带 | 非感知均匀,色盲不可读 | viridis / batlow(见 [setup](setup.md)) |
| 3D 柱状图/饼图 | 透视扭曲数值 | 2D 版本 |
| 精确数值用图表 | 读不出精确值 | 表格 |

## 四、选型后

1. 执行 [setup.md](setup.md) 的全局配置(必做)
2. 如指定期刊,套用 [profiles.md](profiles.md) 的版心/字体
3. 打开对应 `type-*.md` 套模板
4. 出图后跑 [self_check](../scripts/self_check.py) 体检
