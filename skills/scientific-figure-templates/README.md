# 科研绘图十组结构模板

**所有例图均为模拟数据，仅用于模板演示。** 本包有 **10 组结构 × 8 类图 × 3 场景 = 240 张主例图**，另有 **60 张配色示例、12 套独立备选配色及 27 张预览**。所有原图为白底、600 dpi、quality=90 JPEG，多面板画布随内容扩展。

模板保留中文 SimHei、英文数字 Times New Roman、四边稍粗封闭、左下向内刻度、虚线网格与带框图例。结构与颜色独立选择；改变布局不会重抽模拟观测。

- [Skill 入口](SKILL.md) · [结构说明](references/templates.md) · [配色及 HEX](references/palettes.md)
- [数据和统计定义](references/data-and-statistics.md) · [论文参考](references/paper-references.md)
- [逐图清单](examples/manifest.json) · [验证报告](examples/validation.json)

## 先用同一配色判断结构

这两张图将十组全部换成 P01；展示实际的分面、横向、两层、并列和嵌套分类组织差异。

[同色折线结构对照](previews/line_same_palette.jpg) · [同色柱状结构对照](previews/bar_same_palette.jpg)

## 十种结构与全部预览

01 保留叠加比较的基准；02–06 重做组织方式；07–10 是新增结构。热图和部分区间图按数据语义保留自然布局，结构差异以折线/柱状最完整。

| 编号 | 结构 | 24 张主例图总览 | 3 套配色示例 |
|---|---|---|---|
| 01 | 标准叠加 | [全部场景](previews/01_overview.jpg) | [配色比较](previews/01_palette_comparison.jpg) |
| 02 | 纵向分面 | [全部场景](previews/02_overview.jpg) | [配色比较](previews/02_palette_comparison.jpg) |
| 03 | 横向比较 | [全部场景](previews/03_overview.jpg) | [配色比较](previews/03_palette_comparison.jpg) |
| 04 | 单色分栏 | [全部场景](previews/04_overview.jpg) | [配色比较](previews/04_palette_comparison.jpg) |
| 05 | 原始数据优先 | [全部场景](previews/05_overview.jpg) | [配色比较](previews/05_palette_comparison.jpg) |
| 06 | 区段对照 | [全部场景](previews/06_overview.jpg) | [配色比较](previews/06_palette_comparison.jpg) |
| 07 | 直接标识 | [全部场景](previews/07_overview.jpg) | [配色比较](previews/07_palette_comparison.jpg) |
| 08 | 均值波动双层 | [全部场景](previews/08_overview.jpg) | [配色比较](previews/08_palette_comparison.jpg) |
| 09 | 汇总原始并列 | [全部场景](previews/09_overview.jpg) | [配色比较](previews/09_palette_comparison.jpg) |
| 10 | 组别区段矩阵 | [全部场景](previews/10_overview.jpg) | [配色比较](previews/10_palette_comparison.jpg) |

[十组折线 × 三场景](previews/line_comparison.jpg) · [十组柱状 × 三场景](previews/bar_comparison.jpg)

[新增四组折线](previews/line_new_comparison.jpg) · [新增四组柱状](previews/bar_new_comparison.jpg) · [22 个配色入口的色卡](previews/palette_catalog.jpg)

## 240 张主例图与原始 CSV

每一行读取同一份 CSV。全数据比较域一致；横向、窗口分面和双层 SD 图的实际面板坐标按结构适配，见统计说明与 manifest。

| 模拟场景 | 数据 | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| line_01 电池循环容量保持 | [CSV](data/line_01.csv) | [01](examples/01/line_01.jpg) | [02](examples/02/line_01.jpg) | [03](examples/03/line_01.jpg) | [04](examples/04/line_01.jpg) | [05](examples/05/line_01.jpg) | [06](examples/06/line_01.jpg) | [07](examples/07/line_01.jpg) | [08](examples/08/line_01.jpg) | [09](examples/09/line_01.jpg) | [10](examples/10/line_01.jpg) |
| line_02 细胞增殖时间曲线 | [CSV](data/line_02.csv) | [01](examples/01/line_02.jpg) | [02](examples/02/line_02.jpg) | [03](examples/03/line_02.jpg) | [04](examples/04/line_02.jpg) | [05](examples/05/line_02.jpg) | [06](examples/06/line_02.jpg) | [07](examples/07/line_02.jpg) | [08](examples/08/line_02.jpg) | [09](examples/09/line_02.jpg) | [10](examples/10/line_02.jpg) |
| line_03 模型训练收敛 | [CSV](data/line_03.csv) | [01](examples/01/line_03.jpg) | [02](examples/02/line_03.jpg) | [03](examples/03/line_03.jpg) | [04](examples/04/line_03.jpg) | [05](examples/05/line_03.jpg) | [06](examples/06/line_03.jpg) | [07](examples/07/line_03.jpg) | [08](examples/08/line_03.jpg) | [09](examples/09/line_03.jpg) | [10](examples/10/line_03.jpg) |
| bar_01 催化剂温度响应 | [CSV](data/bar_01.csv) | [01](examples/01/bar_01.jpg) | [02](examples/02/bar_01.jpg) | [03](examples/03/bar_01.jpg) | [04](examples/04/bar_01.jpg) | [05](examples/05/bar_01.jpg) | [06](examples/06/bar_01.jpg) | [07](examples/07/bar_01.jpg) | [08](examples/08/bar_01.jpg) | [09](examples/09/bar_01.jpg) | [10](examples/10/bar_01.jpg) |
| bar_02 成像算法噪声鲁棒性 | [CSV](data/bar_02.csv) | [01](examples/01/bar_02.jpg) | [02](examples/02/bar_02.jpg) | [03](examples/03/bar_02.jpg) | [04](examples/04/bar_02.jpg) | [05](examples/05/bar_02.jpg) | [06](examples/06/bar_02.jpg) | [07](examples/07/bar_02.jpg) | [08](examples/08/bar_02.jpg) | [09](examples/09/bar_02.jpg) | [10](examples/10/bar_02.jpg) |
| bar_03 水样污染物去除 | [CSV](data/bar_03.csv) | [01](examples/01/bar_03.jpg) | [02](examples/02/bar_03.jpg) | [03](examples/03/bar_03.jpg) | [04](examples/04/bar_03.jpg) | [05](examples/05/bar_03.jpg) | [06](examples/06/bar_03.jpg) | [07](examples/07/bar_03.jpg) | [08](examples/08/bar_03.jpg) | [09](examples/09/bar_03.jpg) | [10](examples/10/bar_03.jpg) |
| scatter_01 材料孔隙率与热导率 | [CSV](data/scatter_01.csv) | [01](examples/01/scatter_01.jpg) | [02](examples/02/scatter_01.jpg) | [03](examples/03/scatter_01.jpg) | [04](examples/04/scatter_01.jpg) | [05](examples/05/scatter_01.jpg) | [06](examples/06/scatter_01.jpg) | [07](examples/07/scatter_01.jpg) | [08](examples/08/scatter_01.jpg) | [09](examples/09/scatter_01.jpg) | [10](examples/10/scatter_01.jpg) |
| scatter_02 传感器标定 | [CSV](data/scatter_02.csv) | [01](examples/01/scatter_02.jpg) | [02](examples/02/scatter_02.jpg) | [03](examples/03/scatter_02.jpg) | [04](examples/04/scatter_02.jpg) | [05](examples/05/scatter_02.jpg) | [06](examples/06/scatter_02.jpg) | [07](examples/07/scatter_02.jpg) | [08](examples/08/scatter_02.jpg) | [09](examples/09/scatter_02.jpg) | [10](examples/10/scatter_02.jpg) |
| scatter_03 降水与生态生产力 | [CSV](data/scatter_03.csv) | [01](examples/01/scatter_03.jpg) | [02](examples/02/scatter_03.jpg) | [03](examples/03/scatter_03.jpg) | [04](examples/04/scatter_03.jpg) | [05](examples/05/scatter_03.jpg) | [06](examples/06/scatter_03.jpg) | [07](examples/07/scatter_03.jpg) | [08](examples/08/scatter_03.jpg) | [09](examples/09/scatter_03.jpg) | [10](examples/10/scatter_03.jpg) |
| box_01 药物干预后细胞因子 | [CSV](data/box_01.csv) | [01](examples/01/box_01.jpg) | [02](examples/02/box_01.jpg) | [03](examples/03/box_01.jpg) | [04](examples/04/box_01.jpg) | [05](examples/05/box_01.jpg) | [06](examples/06/box_01.jpg) | [07](examples/07/box_01.jpg) | [08](examples/08/box_01.jpg) | [09](examples/09/box_01.jpg) | [10](examples/10/box_01.jpg) |
| box_02 薄膜制备工艺比较 | [CSV](data/box_02.csv) | [01](examples/01/box_02.jpg) | [02](examples/02/box_02.jpg) | [03](examples/03/box_02.jpg) | [04](examples/04/box_02.jpg) | [05](examples/05/box_02.jpg) | [06](examples/06/box_02.jpg) | [07](examples/07/box_02.jpg) | [08](examples/08/box_02.jpg) | [09](examples/09/box_02.jpg) | [10](examples/10/box_02.jpg) |
| box_03 算法运行延迟 | [CSV](data/box_03.csv) | [01](examples/01/box_03.jpg) | [02](examples/02/box_03.jpg) | [03](examples/03/box_03.jpg) | [04](examples/04/box_03.jpg) | [05](examples/05/box_03.jpg) | [06](examples/06/box_03.jpg) | [07](examples/07/box_03.jpg) | [08](examples/08/box_03.jpg) | [09](examples/09/box_03.jpg) | [10](examples/10/box_03.jpg) |
| violin_01 药物干预后细胞因子 | [CSV](data/violin_01.csv) | [01](examples/01/violin_01.jpg) | [02](examples/02/violin_01.jpg) | [03](examples/03/violin_01.jpg) | [04](examples/04/violin_01.jpg) | [05](examples/05/violin_01.jpg) | [06](examples/06/violin_01.jpg) | [07](examples/07/violin_01.jpg) | [08](examples/08/violin_01.jpg) | [09](examples/09/violin_01.jpg) | [10](examples/10/violin_01.jpg) |
| violin_02 薄膜制备工艺比较 | [CSV](data/violin_02.csv) | [01](examples/01/violin_02.jpg) | [02](examples/02/violin_02.jpg) | [03](examples/03/violin_02.jpg) | [04](examples/04/violin_02.jpg) | [05](examples/05/violin_02.jpg) | [06](examples/06/violin_02.jpg) | [07](examples/07/violin_02.jpg) | [08](examples/08/violin_02.jpg) | [09](examples/09/violin_02.jpg) | [10](examples/10/violin_02.jpg) |
| violin_03 算法运行延迟 | [CSV](data/violin_03.csv) | [01](examples/01/violin_03.jpg) | [02](examples/02/violin_03.jpg) | [03](examples/03/violin_03.jpg) | [04](examples/04/violin_03.jpg) | [05](examples/05/violin_03.jpg) | [06](examples/06/violin_03.jpg) | [07](examples/07/violin_03.jpg) | [08](examples/08/violin_03.jpg) | [09](examples/09/violin_03.jpg) | [10](examples/10/violin_03.jpg) |
| histogram_01 纳米颗粒粒径分布 | [CSV](data/histogram_01.csv) | [01](examples/01/histogram_01.jpg) | [02](examples/02/histogram_01.jpg) | [03](examples/03/histogram_01.jpg) | [04](examples/04/histogram_01.jpg) | [05](examples/05/histogram_01.jpg) | [06](examples/06/histogram_01.jpg) | [07](examples/07/histogram_01.jpg) | [08](examples/08/histogram_01.jpg) | [09](examples/09/histogram_01.jpg) | [10](examples/10/histogram_01.jpg) |
| histogram_02 仪器测量误差分布 | [CSV](data/histogram_02.csv) | [01](examples/01/histogram_02.jpg) | [02](examples/02/histogram_02.jpg) | [03](examples/03/histogram_02.jpg) | [04](examples/04/histogram_02.jpg) | [05](examples/05/histogram_02.jpg) | [06](examples/06/histogram_02.jpg) | [07](examples/07/histogram_02.jpg) | [08](examples/08/histogram_02.jpg) | [09](examples/09/histogram_02.jpg) | [10](examples/10/histogram_02.jpg) |
| histogram_03 单细胞荧光分布 | [CSV](data/histogram_03.csv) | [01](examples/01/histogram_03.jpg) | [02](examples/02/histogram_03.jpg) | [03](examples/03/histogram_03.jpg) | [04](examples/04/histogram_03.jpg) | [05](examples/05/histogram_03.jpg) | [06](examples/06/histogram_03.jpg) | [07](examples/07/histogram_03.jpg) | [08](examples/08/histogram_03.jpg) | [09](examples/09/histogram_03.jpg) | [10](examples/10/histogram_03.jpg) |
| heatmap_01 热处理工艺性能窗口 | [CSV](data/heatmap_01.csv) | [01](examples/01/heatmap_01.jpg) | [02](examples/02/heatmap_01.jpg) | [03](examples/03/heatmap_01.jpg) | [04](examples/04/heatmap_01.jpg) | [05](examples/05/heatmap_01.jpg) | [06](examples/06/heatmap_01.jpg) | [07](examples/07/heatmap_01.jpg) | [08](examples/08/heatmap_01.jpg) | [09](examples/09/heatmap_01.jpg) | [10](examples/10/heatmap_01.jpg) |
| heatmap_02 基因表达响应 | [CSV](data/heatmap_02.csv) | [01](examples/01/heatmap_02.jpg) | [02](examples/02/heatmap_02.jpg) | [03](examples/03/heatmap_02.jpg) | [04](examples/04/heatmap_02.jpg) | [05](examples/05/heatmap_02.jpg) | [06](examples/06/heatmap_02.jpg) | [07](examples/07/heatmap_02.jpg) | [08](examples/08/heatmap_02.jpg) | [09](examples/09/heatmap_02.jpg) | [10](examples/10/heatmap_02.jpg) |
| heatmap_03 跨数据集模型泛化 | [CSV](data/heatmap_03.csv) | [01](examples/01/heatmap_03.jpg) | [02](examples/02/heatmap_03.jpg) | [03](examples/03/heatmap_03.jpg) | [04](examples/04/heatmap_03.jpg) | [05](examples/05/heatmap_03.jpg) | [06](examples/06/heatmap_03.jpg) | [07](examples/07/heatmap_03.jpg) | [08](examples/08/heatmap_03.jpg) | [09](examples/09/heatmap_03.jpg) | [10](examples/10/heatmap_03.jpg) |
| interval_01 材料改性效果差值 | [CSV](data/interval_01.csv) | [01](examples/01/interval_01.jpg) | [02](examples/02/interval_01.jpg) | [03](examples/03/interval_01.jpg) | [04](examples/04/interval_01.jpg) | [05](examples/05/interval_01.jpg) | [06](examples/06/interval_01.jpg) | [07](examples/07/interval_01.jpg) | [08](examples/08/interval_01.jpg) | [09](examples/09/interval_01.jpg) | [10](examples/10/interval_01.jpg) |
| interval_02 干预实验效果差值 | [CSV](data/interval_02.csv) | [01](examples/01/interval_02.jpg) | [02](examples/02/interval_02.jpg) | [03](examples/03/interval_02.jpg) | [04](examples/04/interval_02.jpg) | [05](examples/05/interval_02.jpg) | [06](examples/06/interval_02.jpg) | [07](examples/07/interval_02.jpg) | [08](examples/08/interval_02.jpg) | [09](examples/09/interval_02.jpg) | [10](examples/10/interval_02.jpg) |
| interval_03 模型消融效果差值 | [CSV](data/interval_03.csv) | [01](examples/01/interval_03.jpg) | [02](examples/02/interval_03.jpg) | [03](examples/03/interval_03.jpg) | [04](examples/04/interval_03.jpg) | [05](examples/05/interval_03.jpg) | [06](examples/06/interval_03.jpg) | [07](examples/07/interval_03.jpg) | [08](examples/08/interval_03.jpg) | [09](examples/09/interval_03.jpg) | [10](examples/10/interval_03.jpg) |

## 60 张备选配色单图

| 结构 | 方案 | 折线场景 01 | 柱状场景 01 |
|---|---|---|---|
| 01 标准叠加 | P01 海军蓝与砖红 | [折线](examples/palettes/01/P01/line_01.jpg) | [柱状](examples/palettes/01/P01/bar_01.jpg) |
| 01 标准叠加 | P02 湖蓝与赭金 | [折线](examples/palettes/01/P02/line_01.jpg) | [柱状](examples/palettes/01/P02/bar_01.jpg) |
| 01 标准叠加 | P03 靛蓝与陶土 | [折线](examples/palettes/01/P03/line_01.jpg) | [柱状](examples/palettes/01/P03/bar_01.jpg) |
| 02 纵向分面 | P01 海军蓝与砖红 | [折线](examples/palettes/02/P01/line_01.jpg) | [柱状](examples/palettes/02/P01/bar_01.jpg) |
| 02 纵向分面 | P04 森林与梅紫 | [折线](examples/palettes/02/P04/line_01.jpg) | [柱状](examples/palettes/02/P04/bar_01.jpg) |
| 02 纵向分面 | P05 墨青与栗棕 | [折线](examples/palettes/02/P05/line_01.jpg) | [柱状](examples/palettes/02/P05/bar_01.jpg) |
| 03 横向比较 | P01 海军蓝与砖红 | [折线](examples/palettes/03/P01/line_01.jpg) | [柱状](examples/palettes/03/P01/bar_01.jpg) |
| 03 横向比较 | P06 莓红与灰蓝 | [折线](examples/palettes/03/P06/line_01.jpg) | [柱状](examples/palettes/03/P06/bar_01.jpg) |
| 03 横向比较 | P07 紫灰与芥金 | [折线](examples/palettes/03/P07/line_01.jpg) | [柱状](examples/palettes/03/P07/bar_01.jpg) |
| 04 单色分栏 | P01 海军蓝与砖红 | [折线](examples/palettes/04/P01/line_01.jpg) | [柱状](examples/palettes/04/P01/bar_01.jpg) |
| 04 单色分栏 | P08 石板与铜绿 | [折线](examples/palettes/04/P08/line_01.jpg) | [柱状](examples/palettes/04/P08/bar_01.jpg) |
| 04 单色分栏 | P09 海洋与赤铁 | [折线](examples/palettes/04/P09/line_01.jpg) | [柱状](examples/palettes/04/P09/bar_01.jpg) |
| 05 原始数据优先 | P01 海军蓝与砖红 | [折线](examples/palettes/05/P01/line_01.jpg) | [柱状](examples/palettes/05/P01/bar_01.jpg) |
| 05 原始数据优先 | P10 松绿与砂岩 | [折线](examples/palettes/05/P10/line_01.jpg) | [柱状](examples/palettes/05/P10/bar_01.jpg) |
| 05 原始数据优先 | P11 蓝紫与干玫瑰 | [折线](examples/palettes/05/P11/line_01.jpg) | [柱状](examples/palettes/05/P11/bar_01.jpg) |
| 06 区段对照 | P01 海军蓝与砖红 | [折线](examples/palettes/06/P01/line_01.jpg) | [柱状](examples/palettes/06/P01/bar_01.jpg) |
| 06 区段对照 | P12 铁灰与暗金 | [折线](examples/palettes/06/P12/line_01.jpg) | [柱状](examples/palettes/06/P12/bar_01.jpg) |
| 06 区段对照 | P02 湖蓝与赭金 | [折线](examples/palettes/06/P02/line_01.jpg) | [柱状](examples/palettes/06/P02/bar_01.jpg) |
| 07 直接标识 | P01 海军蓝与砖红 | [折线](examples/palettes/07/P01/line_01.jpg) | [柱状](examples/palettes/07/P01/bar_01.jpg) |
| 07 直接标识 | P03 靛蓝与陶土 | [折线](examples/palettes/07/P03/line_01.jpg) | [柱状](examples/palettes/07/P03/bar_01.jpg) |
| 07 直接标识 | P04 森林与梅紫 | [折线](examples/palettes/07/P04/line_01.jpg) | [柱状](examples/palettes/07/P04/bar_01.jpg) |
| 08 均值波动双层 | P01 海军蓝与砖红 | [折线](examples/palettes/08/P01/line_01.jpg) | [柱状](examples/palettes/08/P01/bar_01.jpg) |
| 08 均值波动双层 | P05 墨青与栗棕 | [折线](examples/palettes/08/P05/line_01.jpg) | [柱状](examples/palettes/08/P05/bar_01.jpg) |
| 08 均值波动双层 | P06 莓红与灰蓝 | [折线](examples/palettes/08/P06/line_01.jpg) | [柱状](examples/palettes/08/P06/bar_01.jpg) |
| 09 汇总原始并列 | P01 海军蓝与砖红 | [折线](examples/palettes/09/P01/line_01.jpg) | [柱状](examples/palettes/09/P01/bar_01.jpg) |
| 09 汇总原始并列 | P07 紫灰与芥金 | [折线](examples/palettes/09/P07/line_01.jpg) | [柱状](examples/palettes/09/P07/bar_01.jpg) |
| 09 汇总原始并列 | P08 石板与铜绿 | [折线](examples/palettes/09/P08/line_01.jpg) | [柱状](examples/palettes/09/P08/bar_01.jpg) |
| 10 组别区段矩阵 | P01 海军蓝与砖红 | [折线](examples/palettes/10/P01/line_01.jpg) | [柱状](examples/palettes/10/P01/bar_01.jpg) |
| 10 组别区段矩阵 | P09 海洋与赤铁 | [折线](examples/palettes/10/P09/line_01.jpg) | [柱状](examples/palettes/10/P09/bar_01.jpg) |
| 10 组别区段矩阵 | P10 松绿与砂岩 | [折线](examples/palettes/10/P10/line_01.jpg) | [柱状](examples/palettes/10/P10/bar_01.jpg) |

## 安装和使用

复制整个 `scientific-figure-templates/` 到 `$CODEX_HOME/skills/`；未设置该变量时用 `~/.codex/skills/`。入口名保持不变。

> 使用 $scientific-figure-templates 的 08 结构和 P04 配色，使用我的实验数据，把均值与波动分两层展示。

> 用 $scientific-figure-templates 的 03 结构绘制横向分组柱状图，中文黑体，保留原始点，误差为 SD。

## 从头复现

Python 3.10+。本机字体目录须含 SimHei 与 Times New Roman，字体文件不随包分发。

```bash
python -m pip install -r requirements.txt
python scripts/make_data.py
python scripts/render.py --font-dir /path/to/fonts --no-previews
python scripts/render.py --font-dir /path/to/fonts --palette-samples --kinds line bar --scenes 1 --no-previews
python scripts/preview.py --font-dir /path/to/fonts
python scripts/validate.py --font-dir /path/to/fonts
```

第一条渲染命令生成 240 张默认配色主图；第二条生成策划的 60 张配色例图；预览命令再生成完整 27 张预览。`make_data.py` 用于明确重建演示，会写入本包数据目录；原始的 24 份 CSV 已在本次扩展中逐字节保留。

只渲染指定结构/颜色/场景：

```bash
python scripts/render.py --font-dir /path/to/fonts --styles 03 08 --palettes P04 P09 --kinds line bar --scenes 1 2 --no-previews
```

默认图在 `examples/<结构>/`，备选配色图在 `examples/palettes/<结构>/<配色>/`。同一结构、配色、场景的输出会被明确的重渲染命令更新。要保留旧结果先复制目录，或使用包含完整 `data/` 的新 `--root`。局部渲染只更新对应 manifest 条目；`--no-previews` 时预览不会刷新。

脚本分工：`make_data.py` 生成共享数据；`render.py` 渲染与管理 manifest；`layouts.py` 实现结构；`palettes.py` 提供配色；`preview.py` 生成导航；`validate.py` 检查交付。绘制真实数据时使用 `setup_fonts`、`resolve`、`make_figure`，输入字段见数据说明。

## 检查范围

每次导出检查各数据面板的封闭边框、向内刻度、左下刻度位置、可见虚线网格和文字边界。交付检查 300 张 JPEG 的实际编码/尺寸/600 dpi、共享数据哈希、全数据比较域、可复现性、样本量、直方图端点与归一化、本地文档链接。另对十组 × 三场景 × 两图型共 60 个重建图进行统计审计，检查均值曲线、可见原始点和柱高是否确实对应输入 CSV。

图像尺寸按布局变化，准确尺寸和每个实际面板范围记在 manifest。JPEG quality=90 由导出代码与清单记录，JPEG 标准元数据不保存原始 quality 参数。字体缺失默认报错，只有明确使用 `--allow-font-fallback` 才允许替代，并须披露实际字体。

本包的例图、数据、代码和 skill 属于用户明确要求的模板交付。日常出图仍默认只交付 JPEG，不自动附送其他文件。
