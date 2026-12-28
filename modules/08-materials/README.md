# 08 · UV、绘制与材质

输入为部件网格、涂装归属和 `palette` 的颜色方案。样例中 `paint_各组` 等本组网格与 `palette` 通过后再开始。保留名称、拓扑和装配接口。

| 单独查看 | 要回答的问题 |
|---|---|
| 中性灰模和布线 | 暗线是否来自折面、法线或几何穿插？ |
| UV 棋盘与边界 | 内侧、接缝、极点和窄边是否拉伸或取到背景色？ |
| 无光基础色 | 画错承载面的图案、重影和色差在哪里？ |
| 正式材质与转光 | 明暗是否重复叠加？眼白、虹膜、发片边缘和腮红是否保持预期？ |

样例在自建网格上重绘色层。静态插画项目可单独参考[局部 UV 与柔光诊断](../04-portrait/blender-character-workflow/references/static-illustration-finish.md)。已烘入高光的贴图需另测转光表现。

**产物**　完整部件、材质槽和生效的贴图清单，附棋盘、基础色及着色对照。去掉多余参考体，交给[装配](../10-assembly/)。

- UV　[blender-retopology-uv](../../.agents/skills/blender-retopology-uv/SKILL.md) · [uv-workflow](../../.agents/skills/uv-workflow/SKILL.md) · [closed-surface-uv-coverage](../../.agents/skills/closed-surface-uv-coverage/SKILL.md) · [scenario-blender-uv-baking](../../.agents/skills/scenario-blender-uv-baking/SKILL.md)
- 绘制　[texture-workflow](../../.agents/skills/texture-workflow/SKILL.md) · [hand-painted-style](../../.agents/skills/hand-painted-style/SKILL.md) · [scenario-blender-texturing-shading](../../.agents/skills/scenario-blender-texturing-shading/SKILL.md) · [blender-texture-baking](../../.agents/skills/blender-texture-baking/SKILL.md)
- 材质和灯光　[blender-stylized-npr](../../.agents/skills/blender-stylized-npr/SKILL.md) · [blender-pbr-materials](../../.agents/skills/blender-pbr-materials/SKILL.md) · [blender-lighting-lookdev](../../.agents/skills/blender-lighting-lookdev/SKILL.md) · [scenario-blender-lighting-rendering](../../.agents/skills/scenario-blender-lighting-rendering/SKILL.md)
