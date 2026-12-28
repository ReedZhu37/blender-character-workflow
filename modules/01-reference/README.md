# 01 · 原画拆件与视图规划

从原画确定要补哪些图。只需要拆件清单就停在这里。样例实验使用[独立读图](../03-reconstruction/)，不预先读这份参考图清单。

**通用源码**　[character-reference-planner](https://github.com/ReedZhu37/personal-skills/blob/main/skills/character-reference-planner/SKILL.md) · [清单格式](https://github.com/ReedZhu37/personal-skills/blob/main/skills/character-reference-planner/references/reference-plan.md) · [校验脚本](https://github.com/ReedZhu37/personal-skills/blob/main/skills/character-reference-planner/scripts/check_plan.py)

## 先定拆件，再定视角

1. 用编号标出衣物层次、角色自身左右、不对称点、附件挂点。区分“独立成件”和“单独出图”。标出摘下附件后需要补全的区域。
2. 为每张图写用途、保留项、移除项、补全项和有顺序的参考来源。未见到的背面或连接方式写进 `assumptions`。
3. 若选 [Tripo 单头拟合模板](../04-portrait/)，把同一设计的带发头正、侧、背作为独立组。脸壳用于拟合，发束、耳饰另装。已有同版单头就复用。若选 [R1](../05-anime-head/)，准备四向无发图，避免将两组参考混用。

## 校验与交接

[可运行的拆件示例](reference-plan.example.json)用同一张原图派生佩戴和摘除两种状态。先从角色自身左肩取下肩甲，再检查原先被挡住的布料。将下面的 `$skills` 指向 `personal-skills` 仓库的 `skills` 目录，从本主仓库根目录运行。

```powershell
$skills = '../personal-skills/skills'
python "$skills/character-reference-planner/scripts/check_plan.py" modules/01-reference/reference-plan.example.json
```

应得到 `wear.front` → `coat.clean` 两张静帧。制作时交给 [02](../02-comfy/) 的是实际角色的 `reference-plan.json`。其中 `parts` 按 ID 索引，样例 `plan.json` 的 `parts` 是分类数组，两份文件不可互换。

**仓库内的参考分析工具**　[reference-analysis-validator](../../.agents/skills/reference-analysis-validator/SKILL.md) · [reference-look-calibration](../../.agents/skills/reference-look-calibration/SKILL.md)
