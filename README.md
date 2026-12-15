# GameFX Atlas

面向游戏开发者的 **3D 游戏提示词、制作方案、实时特效与可复现案例知识库**。重点是把“看起来很酷”的 AI 生成结果，拆成能理解、能实现、能验证的制作流程。

## 从这里开始

| 你要做什么 | 阅读 |
|---|---|
| 直接离线浏览 12 张特效卡 | [打开特效图谱](index.html) |
| 用 AI 从零制作可试玩的 3D 网页游戏 | [Three.js 网页游戏提示词](knowledge/prompts/threejs-browser-game.md) |
| 把游戏想法推进到可玩原型 | [AI 3D 游戏制作流程](knowledge/workflows/ai-3d-game-production.md) |
| 把生成模型整理成可用游戏资产 | [3D 资产入引擎流程](knowledge/workflows/asset-to-engine.md) |
| 设计并实现游戏特效 | [游戏 VFX 设计与实现提示词](knowledge/prompts/3d-game-vfx.md) · [VFX 设计手册](knowledge/graphics/vfx-playbook.md) |
| 查找 Trail、粒子、Shader 和生命周期实现模式 | [VFX 工程实现模式](knowledge/graphics/implementation-patterns.md) |
| 查找 GitHub 项目、Skills 和评测 | [GitHub 资源调研](knowledge/research/github-resources.md) |
| 阅读已记录来源与复现状态 | [案例索引](knowledge/cases/README.md) |
| 提交新条目或复现结果 | [贡献指南](CONTRIBUTING.md) · [知识库目录](knowledge/README.md) |

## 收录原则

1. **Star 不是质量分。** Star 用作发现线索；是否推荐还要看相关性、维护情况、许可、可运行性和复现证据。
2. **案例和配方分开。** 展示视频只能说明作者展示了结果，不能证明读者能按同一套输入复现。
3. **来源可追溯。** 记录原作者、源仓库、原帖、所用工具、检查日期与许可证；无法确认的明确写“未核实”。
4. **先灰盒，再精修。** 先让操作、规则和胜负闭环，再投入高模、复杂光效或后处理。
5. **验证结果说实话。** “来源已核验”“项目已运行”“核心循环已试玩”是不同状态，不互相替代。
6. **尊重版权与体积限制。** 默认链接第三方资料，不复制未授权提示词或资产；仓库不收录大体积模型、视频和贴图。

## 项目状态

- GitHub 仓库：[ljy-codes/gamefx-atlas](https://github.com/ljy-codes/gamefx-atlas)
- 项目方向以仓库简介为准，聚焦游戏实时 3D 特效、制作案例、性能优化与工具流程。
- `index.html` 是零构建依赖的静态浏览页，卡片数据维护于 [`data/fx-cards.json`](data/fx-cards.json)，运行 `python scripts/build_catalog.py` 更新目录。
- 初始 GitHub 仓库检查时没有提交或可继承文件；本地知识内容是此轮建立的项目初始版本。
- 调研快照日期：**2026-12-15**。Star 数、许可声明与项目活跃度会变化，应在引用或复现时重新检查。
- 本仓库目前提供原创流程和模板，以及经过筛选的外部资源索引；每个条目的验证状态见对应文档。它不宣称所有第三方项目已经本地复现。
- 当前根目录尚未选择统一内容许可证；第三方项目、提示词、截图和资产仍按各自许可管理。请勿把“被本知识库收录”理解为可自由转载。

