# 03 · 由原画独立重建全身角色

从[完整角色任务单](../../NIGHT_RUN.md)进入。读图只看 `brief/front.png`、`brief/pose.png` 和[分类规则](../../docs/workflow.md)。先定几何、绘制和承载面。不得把其他模块的生成图、模板或粗模当成起始输入。

| 何时执行 | 从仓库根目录运行 | 结果 |
|---|---|---|
| 选好未占用的实验 ID | `python tools/prepare.py --run trial01` | 复制两张原画，建立空计划 |
| `plan.json` 已逐项写明证据、原因和归属 | `python tools/plan.py trial01 freeze` | 保留分类和校验值，创建 `observe.json` |
| 已按几何 ID 填好截面、连接、重建方案和缺口 | `python tools/plan.py trial01 dispatch` | 建立分工和依赖 |
| 分配任务或中途恢复 | `python tools/jobs.py trial01 status` | 只领取 `READY` 项 |

冻结后只观察与本项匹配的参考。缺 Tripo 依据时填 `gap`。保留观察与推断的区别，从空网格、曲线或自建基础体开始。原画判断需要修改时另开实验。

**接口**　`layout` 交付比例和锚点，`palette` 定配色，`rig` 核对动作。先看[分工依赖](../../docs/parallel.md)再交给各工位。最终走[装配](../10-assembly/)及[验收](../11-delivery/)。几何分析工具仅用于允许的原画与自建网格。

**工具**　[初始化](../../tools/prepare.py) · [分类与派发](../../tools/plan.py) · [作业状态](../../tools/jobs.py)

- 配准与多视图检查　[orthographic-registration](../../.agents/skills/orthographic-registration/SKILL.md) · [multiview-constraint-solver](../../.agents/skills/multiview-constraint-solver/SKILL.md) · [landmark-fit-repair](../../.agents/skills/landmark-fit-repair/SKILL.md) · [multiview-fit-loop](../../.agents/skills/multiview-fit-loop/SKILL.md)
- 自建形体　[blender-modeler](../../.agents/skills/blender-modeler/SKILL.md) · [blender-modeling](../../.agents/skills/blender-modeling/SKILL.md) · [wireframe-to-3d](../../.agents/skills/wireframe-to-3d/SKILL.md) · [contour-to-mesh](../../.agents/skills/contour-to-mesh/SKILL.md)
- 雕刻与面流　[scenario-blender-sculpting](../../.agents/skills/scenario-blender-sculpting/SKILL.md) · [blender-sculpting](../../.agents/skills/blender-sculpting/SKILL.md) · [sculpting](../../.agents/skills/sculpting/SKILL.md) · [scenario-blender-retopology](../../.agents/skills/scenario-blender-retopology/SKILL.md) · [retopology](../../.agents/skills/retopology/SKILL.md)
