# 参考图片

- [坐标轴与字号比例参考](examples/axes-style.jpg)：参考封闭坐标框、较粗边框、向内刻度，以及字体与图幅的视觉比例。
- [科研图样式参考](examples/fig9-SIM.jpg)：参考坐标框、图例和浅灰虚线网格。

按 SKILL.md 及当前任务决定具体样式，不照搬图中的图表类型、数据、颜色、背景分区、箭头、注释或具体字号。

## Python 重绘示例

[示例脚本](examples/origin_style.py)使用合成数据，分别生成 [坐标轴示例](examples/axes-style-python.jpg) 和 [科研图样式示例](examples/fig9-SIM-python.jpg)。代码示范封闭坐标轴、字体、图例和标注的实现；它们是可调整的风格示例，不是原图数据的复原。第二图的曲线是演示模型，数据点为合成数据，并非真实拟合。

安装 numpy、matplotlib 和 Pillow 后，运行 `python origin_style.py --out <输出目录>`。根据当前任务修改变量、单位、数据和样式，并遵循技能的输出规范。


