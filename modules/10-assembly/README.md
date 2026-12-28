# 10 · 装配与换装

`assembly` 等本轮全部 `paint_*` 作业和 `rig` 通过后开始。由一位装配者写入总装。其他工位只交付自己的完整部件。先核对[工位依赖](../../docs/parallel.md)，再按部件 ID 记录 Blender 对象、父级、材质槽、默认可见性和换装组。

## 最小换装检查

| 状态 | 操作 | 重点检查 |
|---|---|---|
| 默认全装 | 重开工程，回到第一帧 | 没有重复的身体或参考体，骨架和贴图依赖有效 |
| 单件卸下 | 逐件切换头发、衣层和附件 | 被遮挡面完整，阴影、挂点和关联装饰同步 |
| 重新穿戴 | 在相同姿态还原组合 | 尺度与朝向没有累积偏差，左右挂点正确 |
| 动作极值 | 保持选中的组合播放并停在问题帧 | 袖肘、下摆、发束和装备随动正常，记录穿插部位 |

**样例交接**　写出 `jobs/assembly/result.blend`、`review.json` 及独立证据。将装配映射和已测组合交给[三路审查](../11-delivery/)。发现部件问题时退回对应工位，更新后重查受影响的组合。

**场景和进程**　[blender-scene-setup](../../.agents/skills/blender-scene-setup/SKILL.md) · [blender-core](../../.agents/skills/blender-core/SKILL.md) · [scenario-blender-expert](../../.agents/skills/scenario-blender-expert/SKILL.md) · [text-to-blender](../../.agents/skills/text-to-blender/SKILL.md) · [独立进程入口](../../tools/worker.py)
