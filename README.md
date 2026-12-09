# Codex Skills

这里维护两个可独立安装的 Codex skill。每个 skill 以 `SKILL.md` 为入口，随目录附带所需的界面元数据和参考资料。

| Skill | 适用任务 |
| --- | --- |
| [python-scientific-plotting](skills/python-scientific-plotting/SKILL.md) | 用 Python 从已有数据制作静态科研图。包含绘前确认、坐标轴与字体偏好，以及 JPEG 交付要求。 |
| [software-development](skills/software-development/SKILL.md) | 软件开发、故障排查和方案评估。记录需求澄清、凭据处理、部署与交付验证的个人协作习惯。 |
| [pdf-reading-preferences](skills/pdf-reading-preferences/SKILL.md) | 根据任务优先提取 PDF 文字，在需要视觉信息或验证排版时渲染页面。 |

## 安装与使用

从本仓库根目录执行以下命令，将绘图 skill 安装到当前用户的 Codex skill 搜索目录。最后一行会在已有同名目录时停止。

```sh
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/python-scientific-plotting" &&
  cp -R skills/python-scientific-plotting "$HOME/.agents/skills/"
```

在 Codex 中输入 `$python-scientific-plotting` 显式调用。安装软件开发 skill 时，将命令中的目录名替换为 `software-development`。仅供某个项目使用时，可复制到该项目根目录的 `.agents/skills/`。具体发现规则见 [Codex skills 文档](https://developers.openai.com/codex/skills)。

## 维护

- 在 `skills/<name>/SKILL.md` 保持目录名与 frontmatter 中的 `name` 一致，并用 `description` 说明触发条件。
- `agents/openai.yaml` 提供各 skill 的显示名称和短描述。绘图 skill 的[样式说明](skills/python-scientific-plotting/references/style-reference.md)与示例图片使用相对路径，复制目录时一并保留。
- 更新仓库后，将所需变更同步到已安装的副本。安装步骤使用文件复制，Git 拉取只更新仓库中的版本。
