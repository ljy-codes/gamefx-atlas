# GameFX Atlas 知识库

按任务进入对应主题；外部项目索引与本仓库原创流程分开维护。

## 目录

| 路径 | 用途 |
|---|---|
| [prompts/](prompts/threejs-browser-game.md) | 可改写的游戏制作与 VFX Agent 提示词 |
| [workflows/](workflows/ai-3d-game-production.md) | 从需求、灰盒、资产到验证的落地流程 |
| [graphics/](graphics/vfx-playbook.md) | 特效设计、分层、Trail、粒子、Shader 与工程生命周期 |
| [research/](research/github-resources.md) | GitHub 项目调研、优先级与来源状态 |
| [cases/](cases/README.md) | 外部项目调研与本地复现记录，清楚标明验证边界 |
| [standards/](standards/quality-checklist.md) | 收录标准和质量门槛 |
| [standards/entry-schema.md](standards/entry-schema.md) | 新增提示词、案例、Skill、工具时使用的字段 |
| [../index.html](../index.html) | 12 张原创特效设计配方的离线检索页 |

## 主题路线

1. **立项与范围：** 一句话概念、目标玩家、核心动作、平台、明确不做的内容。
2. **可玩性：** 操作、相机、物理/规则、胜负与重开、关卡节奏。
3. **3D 资产：** 风格指南、生成/建模、拓扑与材质、导出、性能和许可。
4. **实时特效：** 触发条件、轮廓与时序、粒子/材质/灯光、读图优先级和性能降级。
5. **Agent 工作流：** 仓库检查、分阶段实施、自动检查、人工试玩、证据归档。

## 状态标记

- `collected`（收集）：有来源记录，尚未完成内容核验。
- `source-verified`（来源已核验）：已检查原始项目、作者或出处。
- `pending-reproduction`（待复现）：配方信息足够，但本项目尚未按记录运行。
- `reproduced`（已复现）：记录了环境、步骤、结果和可核验的证据。
- `playtested`（已试玩）：人工完成核心循环并记录体验与问题。
- `archived`（归档）：内容过时或链接失效，保留原因和日期。

状态可以按实际证据逐步推进；不能因为 Star 高、README 有截图或有视频就标为已复现。
