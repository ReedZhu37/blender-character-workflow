# 04 · 人物精修与模板拟合

**技能原文**　[blender-character-workflow](blender-character-workflow/SKILL.md) · [完整制作与验收](blender-character-workflow/references/production-workflow.md) · [静态插画质感](blender-character-workflow/references/static-illustration-finish.md) · [Blender 执行与恢复](blender-character-workflow/references/blender-reliability.md) · [许可](blender-character-workflow/LICENSE)

在独立角色工程使用。整包位于 `blender-character-workflow/`，保留了 `agents/`、`references/` 和许可。仓库同名的[独立重建实验](../03-reconstruction/)有单独的任务约定。

| 起点 | 操作与交接 |
|---|---|
| 新角色，只有原画 | 对照[九视图说明](blender-character-workflow/SKILL.md#建模第一步生成九视图参考)，检查水平每隔 45° 的八张图与顶视图。标记推断区域，记录正交相机与尺度 |
| 已有同版 Tripo 单头及获准模板 | [拟合模板](blender-character-workflow/references/production-workflow.md#用-tripo-单头拟合-template)。单头只提供形状，成品保留模板拓扑和原表情。跳过重复生成 |
| 已有角色，只修局部 | 留下可回退版本，固定原机位，记录本轮可改区域和需保护的形态键、材质、头发或身体 |

先隐藏头发、眼妆和颜色，对照正面、左右 45° 和正侧灰模。逐项检查颊面、鼻底、下颌与唇线。拟合版切换形态键 0 和 1，确认原形可以恢复。再单看视线、眨眼、嘴角和刘海遮挡。把已确认的头皮与耳位交给[发型](../06-hair/)，把着色和贴图问题交给[材质](../08-materials/)。

若决定保留 Tripo 原生头壳并重建眼、口，改走 [R1](../05-anime-head/)，先核实原生网格许可及所需资产。

**相关技能**　[character-artist](../../.agents/skills/character-artist/SKILL.md) · [anime-style](../../.agents/skills/anime-style/SKILL.md) · [blender-facial-shapekeys](../../.agents/skills/blender-facial-shapekeys/SKILL.md)
