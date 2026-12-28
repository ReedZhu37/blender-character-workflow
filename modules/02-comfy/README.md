# 02 · 从清单编排 Comfy 画布

**通用源码**　[comfy-character-workflow](https://github.com/ReedZhu37/personal-skills/blob/main/skills/comfy-character-workflow/SKILL.md) · [编排步骤](https://github.com/ReedZhu37/personal-skills/blob/main/skills/comfy-character-workflow/references/compile.md) · [生成器](https://github.com/ReedZhu37/personal-skills/blob/main/skills/comfy-character-workflow/scripts/build_workflow.py) · [画布检查](https://github.com/ReedZhu37/personal-skills/blob/main/skills/comfy-character-workflow/scripts/inspect_template.py)

把 [01](../01-reference/) 的清单交给同版的生成器。以下示例从主仓库根目录执行，两个仓库放在相邻目录。中间文件保存在本机忽略目录，重复练习时换一个新目录。

```powershell
$tool = '../personal-skills/skills/comfy-character-workflow/scripts'
$plan = 'modules/01-reference/reference-plan.example.json'
$work = '.local/comfy-demo'
New-Item -ItemType Directory -Path $work
python "$tool/check_plan.py" $plan
python "$tool/build_workflow.py" $plan --draft --out "$work/prompts.json"
```

复现示例可以直接使用[填好的底稿](prompts.example.json)。第一张保留**角色左肩**的单侧肩甲，第二张保持构图和比例，移除肩甲并补回连续布面。处理自己的清单时，将英文描述填入刚生成的 `prompts.json`，并把下方 `$prompts` 改成 `"$work/prompts.json"`。保留清单校验值，改清单后重新生成底稿。

```powershell
$prompts = 'modules/02-comfy/prompts.example.json'
python "$tool/build_workflow.py" $plan --prompts $prompts --out "$work/character.comfy.json"
python "$tool/inspect_template.py" "$work/character.comfy.json"
```

核对两张图的保存路径和父图顺序，另看检查器的警告。导入时只选 `character.comfy.json`，在唯一输入处放入原画。记录静态检查、实际导入和出图三个结果。以上命令只在本地编排，云端运行和上传需另行确认。
