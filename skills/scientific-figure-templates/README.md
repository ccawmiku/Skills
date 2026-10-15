# 科研绘图六组模板

**全部例图均使用模拟数据，仅用于风格与代码演示。** 六组风格 × 八类数据图 × 每类三套数据 = **144 张单图**，另有 8 张导航预览。每张单图为 3000 × 2280 px、600 dpi、quality=90 的白底 JPEG。

此目录是独立可安装的 skill，保留原科研绘图 skill 的字体、边框、刻度、图例和克制标注偏好，并将浅灰虚线网格加入默认规则。

- [Skill 入口](SKILL.md)
- [六组风格参数](references/templates.md) · [模拟场景与统计定义](references/data-and-statistics.md)
- [6 篇研究论文与统计绘图参考记录](references/paper-references.md)
- [输出清单及数据哈希](examples/manifest.json) · [验证结果](examples/validation.json)

## 先比较折线和柱状图

每行是一组风格，每列是同一套共享场景数据。点、分箱、轴范围与统计量不随风格变化。

[折线图：6 组 × 3 场景](previews/line_comparison.jpg) · [分组柱状图：6 组 × 3 场景](previews/bar_comparison.jpg)

## 每组全部例图预览

| 编号 | 风格 | 预览（每张包含 24 幅缩略图） |
|---|---|---|
| 01 | 蓝橙经典 | [打开总览](previews/01_overview.jpg) |
| 02 | 冷色开放 | [打开总览](previews/02_overview.jpg) |
| 03 | 暖色细纹 | [打开总览](previews/03_overview.jpg) |
| 04 | 黑白印刷 | [打开总览](previews/04_overview.jpg) |
| 05 | 自然低饱和 | [打开总览](previews/05_overview.jpg) |
| 06 | 紫青精确 | [打开总览](previews/06_overview.jpg) |

预览用于选型；正式单图在下面的对应链接中。所有单图不加图内大标题、数值、显著性星号或装饰箭头。

## 全部 144 张单图和 24 份共享数据

同一行的 6 张图使用同一份 CSV。

| 场景 | 共享数据 | 01 | 02 | 03 | 04 | 05 | 06 |
|---|---|---|---|---|---|---|---|
| line_01 电池循环容量保持 | [CSV](data/line_01.csv) | [01](examples/01/line_01.jpg) | [02](examples/02/line_01.jpg) | [03](examples/03/line_01.jpg) | [04](examples/04/line_01.jpg) | [05](examples/05/line_01.jpg) | [06](examples/06/line_01.jpg) |
| line_02 细胞增殖时间曲线 | [CSV](data/line_02.csv) | [01](examples/01/line_02.jpg) | [02](examples/02/line_02.jpg) | [03](examples/03/line_02.jpg) | [04](examples/04/line_02.jpg) | [05](examples/05/line_02.jpg) | [06](examples/06/line_02.jpg) |
| line_03 模型训练收敛 | [CSV](data/line_03.csv) | [01](examples/01/line_03.jpg) | [02](examples/02/line_03.jpg) | [03](examples/03/line_03.jpg) | [04](examples/04/line_03.jpg) | [05](examples/05/line_03.jpg) | [06](examples/06/line_03.jpg) |
| bar_01 催化剂温度响应 | [CSV](data/bar_01.csv) | [01](examples/01/bar_01.jpg) | [02](examples/02/bar_01.jpg) | [03](examples/03/bar_01.jpg) | [04](examples/04/bar_01.jpg) | [05](examples/05/bar_01.jpg) | [06](examples/06/bar_01.jpg) |
| bar_02 成像算法噪声鲁棒性 | [CSV](data/bar_02.csv) | [01](examples/01/bar_02.jpg) | [02](examples/02/bar_02.jpg) | [03](examples/03/bar_02.jpg) | [04](examples/04/bar_02.jpg) | [05](examples/05/bar_02.jpg) | [06](examples/06/bar_02.jpg) |
| bar_03 水样污染物去除 | [CSV](data/bar_03.csv) | [01](examples/01/bar_03.jpg) | [02](examples/02/bar_03.jpg) | [03](examples/03/bar_03.jpg) | [04](examples/04/bar_03.jpg) | [05](examples/05/bar_03.jpg) | [06](examples/06/bar_03.jpg) |
| scatter_01 材料孔隙率与热导率 | [CSV](data/scatter_01.csv) | [01](examples/01/scatter_01.jpg) | [02](examples/02/scatter_01.jpg) | [03](examples/03/scatter_01.jpg) | [04](examples/04/scatter_01.jpg) | [05](examples/05/scatter_01.jpg) | [06](examples/06/scatter_01.jpg) |
| scatter_02 传感器标定 | [CSV](data/scatter_02.csv) | [01](examples/01/scatter_02.jpg) | [02](examples/02/scatter_02.jpg) | [03](examples/03/scatter_02.jpg) | [04](examples/04/scatter_02.jpg) | [05](examples/05/scatter_02.jpg) | [06](examples/06/scatter_02.jpg) |
| scatter_03 降水与生态生产力 | [CSV](data/scatter_03.csv) | [01](examples/01/scatter_03.jpg) | [02](examples/02/scatter_03.jpg) | [03](examples/03/scatter_03.jpg) | [04](examples/04/scatter_03.jpg) | [05](examples/05/scatter_03.jpg) | [06](examples/06/scatter_03.jpg) |
| box_01 药物干预后细胞因子 | [CSV](data/box_01.csv) | [01](examples/01/box_01.jpg) | [02](examples/02/box_01.jpg) | [03](examples/03/box_01.jpg) | [04](examples/04/box_01.jpg) | [05](examples/05/box_01.jpg) | [06](examples/06/box_01.jpg) |
| box_02 薄膜制备工艺比较 | [CSV](data/box_02.csv) | [01](examples/01/box_02.jpg) | [02](examples/02/box_02.jpg) | [03](examples/03/box_02.jpg) | [04](examples/04/box_02.jpg) | [05](examples/05/box_02.jpg) | [06](examples/06/box_02.jpg) |
| box_03 算法运行延迟 | [CSV](data/box_03.csv) | [01](examples/01/box_03.jpg) | [02](examples/02/box_03.jpg) | [03](examples/03/box_03.jpg) | [04](examples/04/box_03.jpg) | [05](examples/05/box_03.jpg) | [06](examples/06/box_03.jpg) |
| violin_01 药物干预后细胞因子 | [CSV](data/violin_01.csv) | [01](examples/01/violin_01.jpg) | [02](examples/02/violin_01.jpg) | [03](examples/03/violin_01.jpg) | [04](examples/04/violin_01.jpg) | [05](examples/05/violin_01.jpg) | [06](examples/06/violin_01.jpg) |
| violin_02 薄膜制备工艺比较 | [CSV](data/violin_02.csv) | [01](examples/01/violin_02.jpg) | [02](examples/02/violin_02.jpg) | [03](examples/03/violin_02.jpg) | [04](examples/04/violin_02.jpg) | [05](examples/05/violin_02.jpg) | [06](examples/06/violin_02.jpg) |
| violin_03 算法运行延迟 | [CSV](data/violin_03.csv) | [01](examples/01/violin_03.jpg) | [02](examples/02/violin_03.jpg) | [03](examples/03/violin_03.jpg) | [04](examples/04/violin_03.jpg) | [05](examples/05/violin_03.jpg) | [06](examples/06/violin_03.jpg) |
| histogram_01 纳米颗粒粒径分布 | [CSV](data/histogram_01.csv) | [01](examples/01/histogram_01.jpg) | [02](examples/02/histogram_01.jpg) | [03](examples/03/histogram_01.jpg) | [04](examples/04/histogram_01.jpg) | [05](examples/05/histogram_01.jpg) | [06](examples/06/histogram_01.jpg) |
| histogram_02 仪器测量误差分布 | [CSV](data/histogram_02.csv) | [01](examples/01/histogram_02.jpg) | [02](examples/02/histogram_02.jpg) | [03](examples/03/histogram_02.jpg) | [04](examples/04/histogram_02.jpg) | [05](examples/05/histogram_02.jpg) | [06](examples/06/histogram_02.jpg) |
| histogram_03 单细胞荧光分布 | [CSV](data/histogram_03.csv) | [01](examples/01/histogram_03.jpg) | [02](examples/02/histogram_03.jpg) | [03](examples/03/histogram_03.jpg) | [04](examples/04/histogram_03.jpg) | [05](examples/05/histogram_03.jpg) | [06](examples/06/histogram_03.jpg) |
| heatmap_01 热处理工艺性能窗口 | [CSV](data/heatmap_01.csv) | [01](examples/01/heatmap_01.jpg) | [02](examples/02/heatmap_01.jpg) | [03](examples/03/heatmap_01.jpg) | [04](examples/04/heatmap_01.jpg) | [05](examples/05/heatmap_01.jpg) | [06](examples/06/heatmap_01.jpg) |
| heatmap_02 基因表达响应 | [CSV](data/heatmap_02.csv) | [01](examples/01/heatmap_02.jpg) | [02](examples/02/heatmap_02.jpg) | [03](examples/03/heatmap_02.jpg) | [04](examples/04/heatmap_02.jpg) | [05](examples/05/heatmap_02.jpg) | [06](examples/06/heatmap_02.jpg) |
| heatmap_03 跨数据集模型泛化 | [CSV](data/heatmap_03.csv) | [01](examples/01/heatmap_03.jpg) | [02](examples/02/heatmap_03.jpg) | [03](examples/03/heatmap_03.jpg) | [04](examples/04/heatmap_03.jpg) | [05](examples/05/heatmap_03.jpg) | [06](examples/06/heatmap_03.jpg) |
| interval_01 材料改性效果差值 | [CSV](data/interval_01.csv) | [01](examples/01/interval_01.jpg) | [02](examples/02/interval_01.jpg) | [03](examples/03/interval_01.jpg) | [04](examples/04/interval_01.jpg) | [05](examples/05/interval_01.jpg) | [06](examples/06/interval_01.jpg) |
| interval_02 干预实验效果差值 | [CSV](data/interval_02.csv) | [01](examples/01/interval_02.jpg) | [02](examples/02/interval_02.jpg) | [03](examples/03/interval_02.jpg) | [04](examples/04/interval_02.jpg) | [05](examples/05/interval_02.jpg) | [06](examples/06/interval_02.jpg) |
| interval_03 模型消融效果差值 | [CSV](data/interval_03.csv) | [01](examples/01/interval_03.jpg) | [02](examples/02/interval_03.jpg) | [03](examples/03/interval_03.jpg) | [04](examples/04/interval_03.jpg) | [05](examples/05/interval_03.jpg) | [06](examples/06/interval_03.jpg) |

## 安装与调用

把整个 `scientific-figure-templates/` 目录复制到 `$CODEX_HOME/skills/`；未设置该变量时使用 `~/.codex/skills/`。不要覆盖整个 Codex 配置目录。

调用示例：

> 使用 $scientific-figure-templates 的 03 组，用我提供的实验数据绘制分组柱状图，误差线为 SD。

> 用 $scientific-figure-templates 的 04 组，调整现有折线图样式，保留原分析及单位。

## 完整复现

环境：Python 3.10+。安装依赖并指定本机已有字体目录。目录应含 SimHei 和 Times New Roman，字体文件不随包分发。

```bash
python -m pip install -r requirements.txt
python scripts/make_data.py
python scripts/render.py --font-dir /path/to/your/fonts
python scripts/validate.py
```

`make_data.py` 明确用于重建模拟数据，会写入本包 `data/`。`render.py` 默认重建本包所有例图及预览。需要保留旧输出时先复制模板目录或指定新的 `--root`（其中须有完整 `data/`）。不要在真实实验目录里用演示生成器替换数据。

只渲染指定风格和图型：

```bash
python scripts/render.py --font-dir /path/to/your/fonts --styles 02 04 --kinds line bar --no-previews
```

局部渲染会更新对应单图和 manifest 条目；加 `--no-previews` 时预览不会自动刷新。完整批次结束后再生成预览，或重新执行完整渲染命令。若字体缺失会报错；只有明确允许替代时使用 `--allow-font-fallback`，并披露替代字体。

可复用 `scripts/render.py` 中的 `STYLES`、`setup_fonts()`、`apply_axes()`、`draw()` 绘制自己的数据。输入字段见 [数据说明](references/data-and-statistics.md)。真实数据需根据实验设计重选统计方法。

## 验证范围

渲染时检查坐标框、向内刻度、左下刻度位置、虚线网格、文字边界、字体缺字告警以及 JPEG 尺寸和 dpi；交付验证检查所有文件、同图型跨风格的 CSV 哈希和轴范围、样本数、固定种子复现和本地文档链接。另已目视检查六组总览及重点单图。

质量参数 90 由导出代码及 manifest 记录；JPEG 文件本身不以标准 metadata 字段保存原始 quality 参数。主图、预览、脚本、数据和独立 skill 均为此次明确要求的模板交付内容；日常出图仍默认只交付 JPEG。
