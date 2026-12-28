# 11 · 三路验收与交付

从磁盘分别重开[同一版总装](../10-assembly/)。审查只读。每项给出对象、视角或帧号、观察结果、证据路径和未覆盖范围。

| 工位 | 检查对象 | 至少能定位到 |
|---|---|---|
| `audit_form` | 轮廓、截面、布线、开边与可拆接口 | 原画对照、灰模和未参与调整的斜视角 |
| `audit_surface` | UV、贴图、内侧、接缝与明暗 | 对象、材质槽、棋盘与基础色对照 |
| `audit_motion` | 权重、换装、动作与穿插 | 动作、帧段、极值姿态和对象对 |

## 样例交付

每个审查目录单独提交 `result.json`、`review.json` 与证据。按[回执格式](../../docs/parallel.md)登记，失败就修复并复查。遇到 `STALE` 先核对上游版本。三项均通过后，`delivery` 打包工程，再次重开，检查贴图、动作和切换。

```powershell
python tools/jobs.py trial01 status
python tools/jobs.py trial01 report
```

第二条命令只输出作业汇总。将实际观察和未测项填入[报告模板](../../docs/review.md)，随 `runs/trial01/jobs/delivery/result.blend` 交付 `runs/trial01/REVIEW.md`。需要 FBX 或 GLB 时另做导出回读，标明检查环境。

- 审查与取景　[blender-asset-qa](../../.agents/skills/blender-asset-qa/SKILL.md) · [animation-quality-gate](../../.agents/skills/animation-quality-gate/SKILL.md) · [blender-camera-framing](../../.agents/skills/blender-camera-framing/SKILL.md)
- 优化与导出　[blender-game-optimization](../../.agents/skills/blender-game-optimization/SKILL.md) · [scenario-blender-export](../../.agents/skills/scenario-blender-export/SKILL.md) · [blender-export-pipelines](../../.agents/skills/blender-export-pipelines/SKILL.md)
