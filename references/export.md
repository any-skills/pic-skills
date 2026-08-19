# 导出与投稿前体检

> 生成图表后的最后一步。先执行 [setup.md](setup.md) 的全局配置(其中已设 `pdf.fonttype=42`)。

## 导出格式

```python
# 矢量格式(投稿首选,无限缩放;pdf.fonttype=42 已在 rcParams 全局设置)
fig.savefig('figure1.pdf',  bbox_inches='tight', pad_inches=0.05)
fig.savefig('figure1.svg',  bbox_inches='tight')

# 高分辨率位图(部分期刊要求 TIFF 600dpi)
fig.savefig('figure1.tiff', dpi=600, bbox_inches='tight')
fig.savefig('figure1.png',  dpi=300, bbox_inches='tight')
```

## 投稿前检查清单

- [ ] `pdf.fonttype=42`(文字可在 Illustrator 编辑)
- [ ] figsize 符合期刊版心(单栏 3.5in / 双栏 7.0in,具体见 [profiles.md](profiles.md))
- [ ] 所有字号 ≥ 7pt(缩版后可读)
- [ ] 色带通过色盲模拟(coblis.com 在线测试),未使用 jet/rainbow
- [ ] 黑白打印仍可区分各组(亮度梯度足够)

## 自动体检

用仓库脚本一键校验,替代手工核对:

```bash
# 静态检查绘图源码(检测 jet、缺失 fonttype、字号过小、savefig 缺 dpi)
python scripts/self_check.py --source my_plot.py

# 检查输出文件(尺寸是否命中版心、位图 dpi、PDF 字体嵌入)
python scripts/self_check.py figure1.pdf --journal nature --column single
```

详见 [self_check.py 用法](../scripts/self_check.py)。
