# research-project-kit

给科研课题搭一套人和 AI 都能接手的项目框架，做成了 Claude Code skill。

新开的 AI 窗口读两份短文档，就知道在做什么、做到哪、东西放哪、什么不能碰。适合深度学习这类要反复跑实验的课题。

## 安装

```bash
git clone https://github.com/hstkwow/research-project-kit.git ~/.claude/skills/research-project-kit
```

## 使用

对 Claude 说"开个新课题，做……"。它会问几个问题，建好框架并填上你的回答。也可以手动运行：

```bash
bash ~/.claude/skills/research-project-kit/scripts/init.sh ~/projects/my-topic
python3 ~/.claude/skills/research-project-kit/scripts/check.py ~/projects/my-topic
```

`init.sh` 不覆盖已有文件。`check.py` 只读，检查没填的占位符、失效链接、没登记的论文、太久没更新的交接文档。只需要 bash 和 Python 3，没有其他依赖。

## 建出来的结构

```
my-topic/
├── CLAUDE.md          总纲：在做什么、怎么跑、规矩
├── AGENTS.md          给其他 AI 工具，指向 CLAUDE.md
├── handoff.md         做到哪、下一步、踩过的坑
├── brainstorm.md      想法，被否的也留着
├── code/              代码
├── experiment/        结论、测评方法、每次实验的结果
├── papers/            论文 PDF、索引、摘要
└── doc/               PPT、参考图、模板
```

## 几条做法

- 跑实验前先写下结果到多少算有用
- 先弄清换随机种子能差多少，小于它的差距不算提升
- 失败的实验和被否的想法都留着，写清原因
- 方案投入实验前，让没参与讨论的 AI 按审稿人的角度审一遍
- 论文写清读到哪一级，只看过摘要的不当作读过

## 致谢

用固定文件承载人和 AI 协作的思路，以及 handoff / brainstorm / results 的分工，参考了 [skJack/research-workflow](https://github.com/skJack/research-workflow)（Apache-2.0）。文档、模板和脚本为重新编写。

## License

Apache License 2.0
