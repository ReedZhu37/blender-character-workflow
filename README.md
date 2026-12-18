# Blender 角色建模实验

在 Blender 中制作可编辑、能换装和播放动作的游戏角色。给定原画和可选三维参考，从图上独立判断结构，建模、展开 UV、绘制、装配并验收。工作区包括一个输入样例、仓库级技能和并行任务工具。

## 从这里开始

在全新目录中打开仓库。只向新会话提供下面这行任务。

> 执行 NIGHT_RUN.md，完成样例角色并交付工程、检查证据和技能使用报告。

```powershell
gh repo clone ReedZhu37/blender-character-workflow -- --depth 1 --single-branch
Set-Location blender-character-workflow
python tools/prepare.py --run trial01
```

最后一条命令只创建实验和两张原画的工作副本。已运行过就让新会话继续同一 ID。代码不会自行决定美术方案。Codex 可直接从第一阶段开始，按 [任务单](NIGHT_RUN.md) 组织多个独立作业。

| 阶段 | 输入与产物 |
|---|---|
| 读图 | 先看两张原画，识别独立构件和绘制项，写计划并冻结 |
| 理解结构 | 只为需要建模的条目查粗模，记录截面、连接、空间关系和建模方案 |
| 制作 | 分发任务，按接口并行建模、绘制与自检 |
| 集成 | 独立装配，检查换装、变形和材质，必要时退回责任人 |
| 交付 | 重新打开成品，输出证据和可复盘记录 |

[工序与数据格式](docs/workflow.md) · [并行分工](docs/parallel.md) · [技能目录](docs/skills.md) · [报告模板](docs/review.md)

## 环境和版本

Python 3.10+、Blender 5.2 LTS。默认检查 PATH 和 Windows 常见安装位置，可设置环境变量 `BLENDER_EXE`。仓库自带技能，按任务选择。图像分析的额外 Python 包见技能目录。准备阶段不加载历史工程、本机模板、外部记忆或个人配置。

主分支管理输入、技能锁、运行工具和规范。每个实验使用新 ID，产物在 Git 忽略的 `runs/<ID>/` 内。手动发布时按授权另存实验分支和报告。不要把实验结果并回样例输入目录。

维护者可单独运行 `python tools/prepare.py --files-only` 校验全部文件，`python tools/prepare.py --deep` 用一次性场景检查工具、参考文件和动作，`python -m unittest discover -s tests` 测试流程。维护检查独立于盲测，制作会话不提前执行。
