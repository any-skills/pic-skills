# 断裂坐标轴(Broken Axis)

> 数据存在量级悬殊的离群值,或两组数值相差数倍时使用,避免小数据被压缩成一条线。
> 先执行 [setup.md](setup.md) 的全局配置。

```python
# pip install brokenaxes
import numpy as np
import matplotlib.pyplot as plt
from brokenaxes import brokenaxes

# 两段 y 轴范围:0-5 和 80-100(中间断开)
fig = plt.figure(figsize=(3.5, 3.0))
bax = brokenaxes(ylims=((0, 5), (80, 100)),
                 hspace=0.08,          # 断裂间隙高度
                 despine=True,
                 diag_color='k',       # "//" 折断符颜色
                 d=0.008)              # "//" 斜线长度

np.random.seed(0)
x = np.arange(1, 6)
bax.bar(x, [1.2, 2.5, 3.1, 1.8, 4.0],
        color='#7B9EA6', width=0.5, edgecolor='k', linewidth=0.6)
bax.bar(x, [0, 0, 0, 85, 92],
        color='#C4956A', width=0.5, edgecolor='k', linewidth=0.6)

bax.set_xlabel('Group')
bax.set_ylabel('Value')
plt.savefig('fig_broken.pdf')
```

**要点**
- 断裂符号("//")必须清晰,提示读者坐标轴不连续
- 谨慎使用:断裂轴可能误导读者对比例的判断,能用对数轴时优先用对数轴
- 断裂间隙(`hspace`)不宜过大
