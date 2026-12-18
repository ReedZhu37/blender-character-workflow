# Blender 角色建模工作流

从原画和三维参考出发，重建可编辑、可换装、能在游戏里运动的角色。**原画定角色，Tripo 提供体积观察，最终网格与材质在 Blender 里制作。** 本仓库以 Crimson 为例，已准备好参考、工具和动作基准，等待第一次完整验证。

[夜间任务单](NIGHT_RUN.md) · [工序与验收](docs/workflow.md) · [6 个 Skill](docs/skills.md) · [样例目录与来源](examples/crimson/README.md) · [复盘模板](docs/review.md)

![Crimson 动作参考。图中为上版 E4，供对照](examples/crimson/baseline/E4-Motion.png)

*上图是上一版 E4 的动作参考。新流程的成品需要在下一次运行中制作。*

## 今晚交给新会话

用 Codex 打开仓库根目录，发下面这段话即可。首次打开私有仓库需要当前用户拥有读取权限。

> 请执行 NIGHT_RUN.md，使用 Crimson 现有参考，在 Blender 中从头完成首轮角色重建、换装和动作验收。按阶段保存，明早给我工程、对照图、自动检查结果和未完成项。不要停在环境检查或只交灰模。

## 拉取与自检

本机已验证 Python 3.14、Blender 5.2 LTS。建议 Python 3.10+。预检只用系统 Python 标准库与 Blender 自带模块。六个技能随仓库放入 `.agents/skills/`，无需另外全局安装。也可直接阅读其中的 SKILL.md。

```powershell
gh repo clone ReedZhu37/blender-character-workflow
Set-Location blender-character-workflow
python tools/prepare.py --deep
```

工具会寻找本机 Blender 5.2。可用 `--blender` 或环境变量 `BLENDER_EXE` 指定路径。只核对文件可运行 `python tools/prepare.py --files-only`。每次真正开工时分配新 ID，例如下面的命令。

```powershell
python tools/prepare.py --deep --run crimson-01
```

- 看到 `PREFLIGHT_OK` 表示准备完毕。命令只生成起始工程与自检记录，后续造型由 Agent 执行。
- `runs/crimson-01/00_start.blend` 内有原骨架和空的部件集合。本机如有匹配的个人研究模板也会载入头部。用 `--no-template` 强制从零做头。参考模型只进一次性场景。
- `runs/crimson-01/preflight.json` 记录参考导入、模板来源类型和实际动作评估。重复 ID 不会覆盖旧实验。
- 多台机器上，个别参考素材不应随工作文件流出。见 [样例说明](examples/crimson/README.md)。素材是私人研究样例，不能按技能的 MIT 许可再分发。

## 用 Git 留下可复现的过程

`main` 保存经核实的工作流、固定版本的工具和不可变样例。新实验用独立分支，如 `experiment/crimson-01`。建议将可重放脚本、使用参数、检查报告与精选对照图放进 `experiments/<ID>/`。大体积 Blender 中间工程、临时贴图、本地模板与日志在被忽略的 `runs/` 或 `.local/`。不要把整台机器的技能目录、服务凭据或其他项目带进来。

本轮仓库不包含 Charakuru、商业扩展、旧生产脚本或线上生成服务。当前的 6 个 MIT 技能在 [版本锁](skills.lock.json) 中记录了来源与逐文件 SHA-256，作者许可在 [notices](notices/) 内。
