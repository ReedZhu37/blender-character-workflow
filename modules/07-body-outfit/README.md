# 07 · 身体、服装与装备

从 `layout` 的尺度、朝向、关节和装配锚点开始。共享接口变化时保留旧版，再复查受影响部件。独立项目接入 [R1 头部](../05-anime-head/) 时，还需要实际颈环点序和法线。

| 工位 | 建模要点 | 交付前先试 |
|---|---|---|
| `body` | 比例、关节环线、颈口与穿衣后会遮住的表面 | 无衣正侧背检查，收肘、抬膝看内侧折叠 |
| `outfit` | 等对应身体通过，按贴身层、外层、衣缘及袖口留余量 | 逐层脱下，检查领口、腋下和下摆。对照抬臂与静止姿态 |
| `gear` | 记录自身左右、局部原点、连接方向、刚性或随动方式 | 从同机位摘下并装回，核对露出的表面和挂点漂移 |

**交接**　每件列出部件 ID、对象名、父级、连接点、可移除状态、遮挡补全和已测姿态。保留独立网格与可编辑 UV，后续进入[绘制](../08-materials/)和[装配](../10-assembly/)。

**工具**　[blender-clothing](../../.agents/skills/blender-clothing/SKILL.md) · [cloth-sim](../../.agents/skills/cloth-sim/SKILL.md) · [scenario-blender-hard-surface](../../.agents/skills/scenario-blender-hard-surface/SKILL.md) · [blender-hardsurface-modeling](../../.agents/skills/blender-hardsurface-modeling/SKILL.md) · [hard-surface](../../.agents/skills/hard-surface/SKILL.md)
