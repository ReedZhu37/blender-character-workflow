# 首批六项工具

以下是本项目固定的六个目录。版本与文件指纹见 [skills.lock.json](../skills.lock.json)。只按阶段调用，避免两个入口重复指挥同一步骤。

| Skill | 工作范围 |
|---|---|
| [scenario-blender-expert](../.agents/skills/scenario-blender-expert/SKILL.md) | 分阶段审片、网格审计、多机位输出。Scenario 工具的同级依赖。 |
| [scenario-blender-retopology](../.agents/skills/scenario-blender-retopology/SKILL.md) | 自建草模的截面、环线、松弛及眼口闭环检查。 |
| [scenario-blender-uv-baking](../.agents/skills/scenario-blender-uv-baking/SKILL.md) | 接缝、UV 畸变、密度和自建高低模的投射检查。 |
| [blender-core](../.agents/skills/blender-core/SKILL.md) | EL4CTEO 的后台工具入口，运行时保持三个目录同级。 |
| [blender-clothing](../.agents/skills/blender-clothing/SKILL.md) | 自建身体上的贴身衣与法线间隙抽查，宽袖另行打版。 |
| [blender-asset-qa](../.agents/skills/blender-asset-qa/SKILL.md) | 资产结构、材质和线框审查，额外做语义错色与动作检查。 |

### 调用路径

上游示例中的 `skills/` 指仓库内的 `.agents/skills/`。在根目录列出可用的后台工具。

```powershell
python .agents/skills/blender-core/scripts/run_in_blender.py --list
```

对自建角色使用 QA 时把文件名换成实际版本，并根据工具文档指定需要检查的对象。

```powershell
$env:BLENDER_EXE = 'D:/Blender/5.2/blender.exe'
python .agents/skills/blender-core/scripts/run_in_blender.py --blend runs/crimson-01/Crimson_review.blend --tool qa_check --require-pass -- --profile game
```

Scenario 的 Python 模块在 Blender 进程内加载。在生产脚本中把各自的 scripts 目录加入 sys.path，参照 [scene.py](../tools/scene.py)。现有预检会查文件指纹、发现入口和导入关键模块。遇到上游提及的其他技能、MCP 服务或平台插件时，优先使用本仓库代码和原生 bpy。未将这些可选项设为默认依赖。

### 版本管理

[Scenario Labs 上游](https://github.com/scenario-labs/skills/tree/ba5474f9524b504f77834029e88bc6eac863325d/skills/dcc/blender) · [MIT 声明](../notices/scenario-labs-LICENSE.txt)

[EL4CTEO 上游](https://github.com/EL4CTEO/blender-skills/tree/164b01d081a3a45920402b527c0dddb4b02a3b14/skills) · [MIT 声明](../notices/EL4CTEO-LICENSE.txt)

后续升级单独提分支。对照上游修订、许可、脚本变更与依赖，更新对应目录和指纹，重新做干净拉取与 Blender 验证。不要在校验报错时只更新哈希。
