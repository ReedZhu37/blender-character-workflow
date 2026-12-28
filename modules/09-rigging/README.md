# 09 · 骨架、蒙皮与动作

[样例](../../NIGHT_RUN.md)中 `rig` 先独立查验骨架和动作，`assembly` 再对最终部件蒙皮。自有角色已有可用骨架时，先在副本中确认原有驱动与权重。

## 通用 Quinn 与 Manny 工具

[blender-quinn-skinning](https://github.com/ReedZhu37/personal-skills/blob/main/skills/blender-quinn-skinning/SKILL.md) · [运行方法](https://github.com/ReedZhu37/personal-skills/blob/main/skills/blender-quinn-skinning/references/tools.md) · [静态检查](https://github.com/ReedZhu37/personal-skills/blob/main/skills/blender-quinn-skinning/scripts/audit_skin.py) · [膝肘局部试算](https://github.com/ReedZhu37/personal-skills/blob/main/skills/blender-quinn-skinning/scripts/hinge.py)

1. 记录静止姿势、单位、骨名、层级和动作槽。先确认姿势真的在变，再检查网格是否跟随。
2. 按关节和衣物层次划区。检查腋下、袖口、肘窝、膝后、手指、发根和刚性附件。样例目标为每点最多四个有效变形影响，裁剪后重新归一化。
3. 分开记录静态报告与动作结果。用同一镜头比较静止、迈步、屈膝、摆臂及循环接缝。记录动作、帧号、对象对和实际穿插区域。局部试算只对已核对的膝肘点集使用。

交给[装配](../10-assembly/)的是已验证的骨架接口、动作槽和待检查的姿态。没有实际播过的动作列入未测范围。

**样例技能**　[scenario-blender-rigging](../../.agents/skills/scenario-blender-rigging/SKILL.md) · [blender-character-rigging](../../.agents/skills/blender-character-rigging/SKILL.md) · [rigging](../../.agents/skills/rigging/SKILL.md) · [scenario-blender-animation](../../.agents/skills/scenario-blender-animation/SKILL.md) · [blender-animation](../../.agents/skills/blender-animation/SKILL.md)
