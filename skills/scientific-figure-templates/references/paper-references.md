# 论文绘图参考与设计转化

检索与核对日期：2026-10-15。联网检索后，读取下列出版社页面、图注，并目视检查 R1–R6 的指定整图。部分 Nature `/figures/N` 页面发生 cookie 重定向；对应主文页面与出版社图像可访问，核对使用主文内图像。这里只收录书目信息、链接和原创的设计观察，不打包论文原图或论文数据。

十组结构模板是多来源启发后的新设计，不是六个期刊的官方样式或原图复刻。边框、字体、向内刻度、虚线网格来自用户偏好，优先于参考论文中不一致的样式。部分原论文包含示意图；仅参考下文点明的数据图板。

## 研究论文

| ID | 论文与来源 | 实际参考的图板 | 提取的设计原则 | 模板如何采用 |
|---|---|---|---|---|
| R1 | [Mastering the game of Go without human knowledge](https://www.nature.com/articles/nature24270), Nature, 2017; DOI `10.1038/nature24270` | Fig. 3 a–c：训练与评估曲线 | 同图多条曲线用少量颜色/线型辨认，布局紧凑 | 01 的清晰多系列折线与 09 的汇总/原始轨迹对照；不沿用游戏数据或其他示意图 |
| R2 | [Network properties determine neural network performance](https://www.nature.com/articles/s41467-024-48069-8), Nature Communications, 2024; DOI `10.1038/s41467-024-48069-8` | Fig. 2：多模型学习曲线与观测点 | 点型辅助区分系列，小图间保持语义一致 | 02 的按组分面与 06 的阶段比较；不沿用原文的局部放大框或对数轴 |
| R3 | [Larger and more instructable language models become less reliable](https://www.nature.com/articles/s41586-024-07930-y), Nature, 2024; DOI `10.1038/s41586-024-07930-y` | Fig. 4：模型缩放散点与系列比较 | 颜色与形状承担不同分类信息，散点轮廓清晰 | 07 的直接系列标识与散点的点型编码；省略密集逐点文字，未采用 Fig. 1 雷达图 |
| R4 | [A tripartite synergistic optimization strategy for zinc-iodine batteries](https://www.nature.com/articles/s41467-024-53800-6), Nature Communications, 2024; DOI `10.1038/s41467-024-53800-6` | Fig. 5 a–e、g：性能曲线、倍率与循环对比 | 多种处理共用一致颜色，重复点与连续趋势并存 | 03/05 的材料性能比较；不采用 5f 三维柱、双轴、箭头及 Fig. 1 示意图 |
| R5 | [Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://www.nature.com/articles/s41586-024-07487-w), Nature, 2024; DOI `10.1038/s41586-024-07487-w` | Fig. 4 a 的箱线数据板及 d–e 的数值矩阵 | 分布用中位数/箱须表达；矩阵用单一连续色标 | 04 的箱体分栏与所有模板的定量热图。模板自行采用 Tukey 须，并不沿用原文的分位须定义；不采用分子结构图 |
| R6 | [Neural network extrapolation to distant regions of the protein fitness landscape](https://www.nature.com/articles/s41467-024-50712-3), Nature Communications, 2024; DOI `10.1038/s41467-024-50712-3` | Fig. 2 b–c 的数据散点、d 的序列熵热图 | 多面板共享视觉语义，使用克制连续色标表达数量 | 10 的按组别/区段组织的数据板与所有模板的连续热图色带；不采用 Fig. 2a 的景观示意图、蛋白图或序列装饰 |

## 统计绘图方法参考

| ID | 来源 | 用于模板的原则 |
|---|---|---|
| M1 | [Bar charts and box plots](https://www.nature.com/articles/nmeth.2807), Nature Methods, 2014; DOI `10.1038/nmeth.2807`；[Visualizing samples with box plots](https://www.nature.com/articles/nmeth.2813), Nature Methods, 2014; DOI `10.1038/nmeth.2813` | 按任务选择柱图或分布图，说明中位数、四分位数和须的含义；03/04 用轮廓/纹理辅助编码 |
| M2 | [Error bars](https://www.nature.com/articles/nmeth.2659), Nature Methods, 2013; DOI `10.1038/nmeth.2659` | 区分 SD、SEM 和 CI，不从误差线重叠直接得出显著性结论 |
| M3 | [Show the dots in plots](https://www.nature.com/articles/s41551-017-0079), Nature Biomedical Engineering, 2017; DOI `10.1038/s41551-017-0079` | 小样本柱图叠加原始观测，避免仅显示均值隐藏分布 |
| M4 | [BoxPlotR: a web tool for generation of box plots](https://www.nature.com/articles/nmeth.2811), Nature Methods, 2014; DOI `10.1038/nmeth.2811` | 明确箱须规则和样本量；分布展示可以叠加原始点 |

## 字体与输出溯源

本次渲染实际注册并核验的字体 family 为 **SimHei** 和 **Times New Roman**。运行环境初始缺少它们，渲染时加载了本地字体文件；字体二进制不随模板包提交。用户复现可通过 `--font-dir` 指向本机已有的对应字体文件。

本次获取路径：[SimHei 字体文件所在仓库](https://github.com/zyh1102/fonts/blob/master/simhei.ttf)、[Times New Roman 字体文件所在仓库](https://github.com/dolbydu/font/blob/master/Serif/Times%20New%20Roman/Times.ttf)。脚本不会自动联网下载字体；实际 family 和软件版本记在 `examples/manifest.json`。此记录仅用于说明此次渲染来源，不表示模板包提供或转授字体文件授权。
