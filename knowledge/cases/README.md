# 案例与来源索引

案例记录的是可检查的外部项目或本地复现结果。每条明确标注它是来源调研、作者展示还是本库实际复现。

| ID | 项目 | 类型 | 当前状态 | 适合研究 |
|---|---|---|---|---|
| CASE-3D-001 | [归藏 Game Skill /《雾锁山门》](guizang-game-skill.md) | Agent Skill + 浏览器 3D 动作展示 | 来源已核验；本库未复现 | VFX 流程、动作手感、移动端交付、资产许可区分 |
| CASE-3D-002 | [Three.js Game Skills](threejs-game-skills.md) | Agent Skill | 来源已核验；本库未复现 | 浏览器游戏技能拆分和可玩游戏 QA |
| CASE-3D-003 | [Pixel VFX Codex](pixel-vfx-codex.md) | 交互式 VFX 案例目录 | 来源已核验；本库未复现 | 特效目录交互、参数控制、阶段化效果设计 |
| CASE-3D-004 | [Reference to Game](reference-to-game.md) | Agent 工作流 + 四个 Three.js 样例 | 来源已核验；本库未复现 | 参考图到可玩项目、视觉比较与证据留存 |

## 状态说明

- **来源已核验：** 已读取公开仓库元数据和 README；未必已检查每个子文件。
- **本库未复现：** 没有在 GameFX Atlas 的固定环境按步骤构建并验证。
- Star / 作者描述 / 在线 Demo 只能证明发现时可看到相应信息；不会自动把案例提升为已复现或质量推荐。

## 新增案例模板

复制以下字段，补充来源与证据：

```yaml
id: CASE-3D-NNN
name:
url:
type: "demo | skill | prompt | tool | benchmark"
checked_at: "YYYY-MM-DD"
stars_snapshot: null
repository_license: "SPDX ID | 未声明 | 未核实"
asset_license:
what_was_checked:
author_claims:
independent_verification:
reproduction:
  environment: "尚未运行"
  commands: []
  result: "未复现"
playtest:
  steps: []
  result: "未试玩"
limitations: []
```

## 长期积累方式

受启发的实现步骤可以写入原创配方，说明参考来源并自行改写；不要无许可地复制完整 Skill、作品媒体或受限制的提示词。需要转载作者原文时，先确认授权，并在条目中保留其许可、作者与原始链接。
