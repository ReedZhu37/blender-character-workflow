# 技能选择与运行

[版本锁](../skills.lock.json) 逐文件记录 55 个技能的校验值与上游版本。它们已安装在仓库的 .agents/skills 下。按岗位选择，打开对应目录内的 SKILL.md 和必要参考。脚本与文档要区分，阅读技能并不代表执行过脚本。多个入口冲突时以本项目的任务约定和实际 Blender 环境为准。

## 按岗位选择

| 用途 | 优先查看 | 额外资料 |
|---|---|---|
| 人体与角色设计 | [character-artist](../.agents/skills/character-artist/SKILL.md)、[人体比例](../.agents/skills/character-artist/references/body-proportions.md)、[面部拓扑](../.agents/skills/character-artist/references/facial-topology.md) | anime-style、blender-modeler。通用比例是起点，原画决定实际造型 |
| 雕刻、放样、重建 | [scenario-blender-sculpting](../.agents/skills/scenario-blender-sculpting/SKILL.md)、[scenario-blender-retopology](../.agents/skills/scenario-blender-retopology/SKILL.md) | blender-sculpting、blender-retopology-uv、sculpting、retopology。对自建网格操作 |
| 曲线和发束 | [曲线与放样](reference/curves.md)、[贝塞尔建面资料](../.agents/skills/wireframe-to-3d/references/blender-patterns.md)、[scenario-blender-hair](../.agents/skills/scenario-blender-hair/SKILL.md) | scenario-blender-geometry-nodes、blender-geometry-nodes、hair-groom、blender-hair-grooming |
| 创建设备、服装及接口 | [blender-clothing](../.agents/skills/blender-clothing/SKILL.md)、scenario-blender-hard-surface | blender-hardsurface-modeling、cloth-sim、hard-surface、blender-modeling |
| 按图校验 | orthographic-registration、multiview-constraint-solver、landmark-fit-repair、multiview-fit-loop | reference-analysis-validator、reference-look-calibration。线稿、轮廓工具只取测量与曲线方法，勿把平面投影当成完整立体模型 |
| UV、绘制与光照 | scenario-blender-uv-baking、scenario-blender-texturing-shading、hand-painted-style、blender-stylized-npr | uv-workflow、texture-workflow、closed-surface-uv-coverage、blender-pbr-materials、blender-texture-baking、blender-lighting-lookdev、scenario-blender-lighting-rendering |
| 蒙皮和动作 | scenario-blender-rigging、blender-facial-shapekeys、scenario-blender-animation、animation-quality-gate | blender-character-rigging、rigging、blender-animation。保留目标骨架接口，避免默认改用其他骨架 |
| 预检和交付 | scenario-blender-expert、blender-core、blender-asset-qa、blender-scene-setup | blender-camera-framing、blender-game-optimization、scenario-blender-export、blender-export-pipelines |

## 工具运行

上游示例的 skills/ 路径应替换为 .agents/skills/。EL4CTEO 入口从同级目录发现工具。Scenario 的 bx 模块在 Blender Python 里导入，参考 [环境试验](../tools/scene.py) 中的导入段。不要把维护试验当成建模脚本。

```powershell
python .agents/skills/blender-core/scripts/run_in_blender.py --list
```

RobLe3 的 text-to-blender 说明 MCP 连接方式。实际连接以本次会话可用工具为准。图像分析脚本可以独立运行。wireframe-to-3d 和 contour-to-mesh 限于适用的线稿或平面轮廓研究；测量前核实投影和遮挡条件。不把照片或粗模纹理直接变成生产面。

**可选的外部图像分析环境**　Windows x64、Python 3.14。已有 .local/vision 时直接用其中的 python.exe。新机器需要相关功能时按锁定版本建独立环境，勿更换 Blender 自带 Python。克隆和建模基础流程不依赖联网。

```powershell
python -m venv .local/vision
./.local/vision/Scripts/python.exe -m pip install --only-binary=:all: -r tools/vision-requirements.txt
```

## 来源和维护

- [Scenario Labs](https://github.com/scenario-labs/skills/tree/ba5474f9524b504f77834029e88bc6eac863325d/skills/dcc/blender) 12 项 · [许可](../notices/scenario-labs-LICENSE.txt)
- [EL4CTEO](https://github.com/EL4CTEO/blender-skills/tree/164b01d081a3a45920402b527c0dddb4b02a3b14/skills) 19 项 · [许可](../notices/EL4CTEO-LICENSE.txt)
- [arjun988](https://github.com/arjun988/blender-skills/tree/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills) 12 项 · [许可](../notices/arjun988-LICENSE.txt)
- [RobLe3](https://github.com/RobLe3/cc-blender-skill/tree/a2634b588e80265e796aa53f8ab178d75105c2af/plugin/skills) 12 项，另附同版本 knowledge/02-curves-surfaces/00-overview.md · [许可](../notices/RobLe3-LICENSE.txt)

第三方文件保留其原有许可。后续变更独立核查依赖、来源和空间范围，更新锁定记录后重新做拉取和进程验证。
