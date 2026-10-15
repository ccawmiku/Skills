# 我的 Codex Skills

集中维护个人创建和定制的 Codex skills。每个 skill 是一个独立目录，本仓库可以持续添加新的 skill。

## Skill 目录

| Skill | 用途 |
| --- | --- |
| [python-scientific-plotting](skills/python-scientific-plotting/SKILL.md) | Python 静态科研绘图的个人样式规范：中英文字体、坐标轴、带边框图例、克制标注，默认交付 600 dpi、质量参数 90 的 JPEG。 |
| [scientific-figure-templates](skills/scientific-figure-templates/SKILL.md) | 十组科研数据图结构：8 类图型、每类 3 套共享模拟数据、240 张主图 + 60 张配色例图，另有 12 套独立配色；含分面、横向、原始数据/汇总组织、虚线网格与复现脚本。[全部例图](skills/scientific-figure-templates/README.md) |
| [software-development](skills/software-development/SKILL.md) | 按用户能力画像协作的软件开发与代码排障：自主承担工程判断，限定调查范围，以必要改动和实际验证控制工作投入。 |

## 仓库结构

```text
skills/
├── python-scientific-plotting/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   └── references/
│       ├── style-reference.md
│       └── examples/
├── scientific-figure-templates/
│   ├── SKILL.md
│   ├── README.md
│   ├── agents/
│   ├── references/
│   ├── scripts/
│   ├── data/
│   ├── examples/
│   └── previews/
└── software-development/
    ├── SKILL.md
    └── agents/openai.yaml
```

每个 `skills/<skill-name>/` 目录保存完整的 skill，包括入口说明和实际需要的参考资料、图片或脚本。系统内置 skills 与插件自带 skills 不收录在这个个人仓库中。

## 本地使用

将需要的 `skills/<skill-name>/` 整个目录复制到个人 Codex skills 目录中：`$CODEX_HOME/skills/`，未设置 `CODEX_HOME` 时使用 `~/.codex/skills/`。保留每个 skill 的独立目录，不要将本仓库直接覆盖到整个 Codex 配置目录。

例如绘图 skill 可以通过 `$python-scientific-plotting` 显式调用。

## 添加与更新

新增 skill 时，在 `skills/` 下添加独立目录及其 `SKILL.md`，并更新上面的目录索引。修改本地已安装的 skill 后，将修改同步到仓库中的对应目录再提交；仓库与本地安装目录不会自动同步。

参考图片只用于各 skill 中说明的用途，不因为被收录而成为通用要求。
