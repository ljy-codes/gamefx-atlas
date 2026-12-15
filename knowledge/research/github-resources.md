# GitHub 调研：实时 3D 游戏特效、提示词与制作工作流

**检查日期：2026-12-15**  
**目标仓库：** [ljy-codes/gamefx-atlas](https://github.com/ljy-codes/gamefx-atlas)  
**目标仓库检查结果：** 公开仓库，默认分支 `main`，0 stars，根许可证未声明，查询时仓库为空、无提交。  
**筛选规则：** Star 用作发现入口，优先级按对实时游戏特效知识库的适用性、实际案例、工作流和来源透明度排列。表中 Star 为 GitHub API 在检查日的快照，并非质量分。

API 原始字段摘要与搜索词保存在 [`data/github-snapshot.json`](../../data/github-snapshot.json)。`license_api: NOASSERTION` 只表示自动识别未给出标准 SPDX；表中涉及这些项目的实际授权范围已另外读取 LICENSE / RIGHTS，不用该字段替代人工核对。

## 优先研究

| 优先级 | 仓库 | Star 快照 | 为什么值得看 | 使用边界 |
|---|---|---:|---|---|
| A | [op7418/guizang-game-skill](https://github.com/op7418/guizang-game-skill) | 593 | 以实际浏览器 3D 动作游戏《雾锁山门》说明 Agent 制作流程，覆盖从素材、动作、战斗手感与特效到打包；分享了单文件和移动端的经验。仓库声明 Skill 为 AGPL-3.0。 | 作者明确说明 Skill 完整走过的案例有限；演示游戏内容另有版权，不随 Skill 许可证开放。需要素材服务或预算时先核实费用与条款。适合研究具体踩坑和特效流程，不应把项目自述当作独立复现结论。 |
| A | [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) | 3,780 | 专注可玩 Three.js 网页游戏的 Agent Skills，涉及玩法、美术、UI、QA 和可选 AI 资产生成。仓库标注 MIT。 | 需要查看其当前 Skill 文件和工具依赖；Star 与作者展示不能代替本地验证。 |
| A | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 15,351 | 维护多个游戏引擎的 Agent Skill 目录和路由器。README 在检查时标注 82 skills、12 engines，并包括 Game Loop 和试玩优化方向。仓库标注 Apache-2.0。 | 目录是发现和任务路由入口；每个下游 Skill 有自己的版本、兼容性、外部工具与许可边界。 |
| A | [888wing/pixel-vfx-codex](https://github.com/888wing/pixel-vfx-codex) | 195 | 交互式像素风 VFX 编目，包含可调效果、分阶段效果组合和不同镜头；适合研究效果目录、参数控件和“一份定义，多种观察角度”的展示方式。已读取根 LICENSE，声明 MIT 并附上游 notices。 | 重点是像素风 / 2D / 2.5D 表现。GitHub API 显示 `NOASSERTION`，不能由此推断没有许可；其 LICENSE 明确区分上游代码与网站 UI、媒体、音乐的范围。 |
| A | [TripoGrowthLab/vibe-gaming-interactive-playbook](https://github.com/TripoGrowthLab/vibe-gaming-interactive-playbook) | 20 | 示例把需求澄清、灰盒、试玩、修玩法与替换 3D 资产分阶段；和“先验证可玩性，再精修外观”的路线一致。LICENSE 声明原创提示词、示例代码、资产清单与文档适用 MIT。 | 3D 模型、商标与第三方依赖不属于该授权范围；实际生成资产按服务条款和账户权限确认。 |
| B | [gokayfem/reference-to-game](https://github.com/gokayfem/reference-to-game) | 437 | 将图像、视频、模型和文字参考转成可玩游戏，提供四个 Three.js 案例和视觉一致性检查；适合研究参考图如何转成风格约束和证据。仓库标注 MIT。 | 展示案例不等于受控基准或逐一复现本库内容；原始参考、生成素材的再使用权单独核实。 |
| B | [flowith-ai/awesome-gpt-6.3-astra](https://github.com/flowith-ai/awesome-gpt-6.3-astra) | 322 | 大型 AI 生成作品目录，记录原作者帖子、作品预览和部分制作方式，可研究案例来源溯源和发现流程。根目录声明 CC0。 | 清单许可不覆盖每个被收录的作品、提示词、图片、视频或第三方资产。展示案例也不意味着提示词已复现。 |
| B | [TripoGrowthLab/awesome-3d-prompts](https://github.com/TripoGrowthLab/awesome-3d-prompts) | 56 | 汇集 3D 场景、游戏和资产类提示词；能发现输入与原帖入口。LICENSE 声明原创工具与编辑文档为 MIT。 | 第三方提示词、引用、预览图片、视频、链接项目与资产保留原权利。还需区分作者提供的原 Prompt 和整理者按来源改写的 brief；逐条确认。 |
| B | [htdt/godogen](https://github.com/htdt/godogen) | 7,689 | 面向游戏制作 Agent 的引擎指南和资产生成 Skill；README 包含 Three.js 等引擎陷阱、截图捕获与素材工具信息。仓库标注 MIT。 | 上游 README 说明项目已从早期详细工作流转向更小的 building blocks；不要套用旧版教程或默认外部 AI 资产服务免费。 |
| B | [patch-gg/pixelfx](https://github.com/patch-gg/pixelfx) | 12,852 | 244 个像素特效以小段代码表达，并提供 Agent Skill；适合研究特效的参数化和快速预览。仓库标注 MIT。 | 属于像素 / 2D 特效参考，不是 Three.js、Unity 或 Unreal 3D VFX 技术方案。 |
| B | [sebnado/worldbuild-bench](https://github.com/sebnado/worldbuild-bench) | 9 | 采用固定 brief 和测试流程比较 AI 生成 3D 网页游戏；其价值在于提示“能渲染、能构建、好不好玩”是不同问题。仓库标注 MIT。 | 小型公开基准不能说明所有游戏任务或模型的总体表现；读者应查看实际样本、脚本和评测限制。 |
| B | [Bingeljell/image-to-3dlab](https://github.com/Bingeljell/image-to-3dlab) | 1,441 | 开源的本地 3D 资产生成 / 整理工作流；README 说明目标是生成、清理、绑定、动画并记录资产许可，仓库标注 Apache-2.0。 | 属于资产流水线，不是游戏特效库；GPU、模型权重、导出格式、系统需求与具体素材许可应按当前版本验证。 |
| B | [chongdashu/vibejam-starter-pack](https://github.com/chongdashu/vibejam-starter-pack) | 157 | 收录 Three.js / Phaser Agent Skills、starter 项目和提示词，可参考如何把示范工程、技能说明和模板放在同一仓库。 | GitHub API 未检测到根许可证；复用代码、模型和图片前需确认各自的许可。 |
| B | [liyupi/awesome-vibe-coding-websites](https://github.com/liyupi/awesome-vibe-coding-websites) | 516 | 页面与 3D 游戏模板带有提示词和 DESIGN.md；可研究怎样把视觉描述写成具体 brief。 | LICENSE 指出提示词与文档为 CC BY-NC 4.0；商业使用与客户工作、完整演示源码另有要求，预览截图仅供观看。这里只链接和总结结构，不转载原文或媒体。 |
| C | [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | 43,252 | 以角色和工作流组织多 Agent 游戏开发，仓库标注 MIT；可以参考策划、实现和 QA 的职责组织。 | 面向 Claude Code 的工作室式组织，不是实时特效目录或统一提示词。 |

## 上游官方文档：用于落地验证

知识条目优先链接引擎官方 API 与工作流文档。实际 API 和推荐做法会随版本变化；引擎切换或项目升级时更新对应链接和版本。

| 引擎 / API | 官方入口 | 可用于核对 |
|---|---|---|
| Three.js | [ShaderMaterial](https://threejs.org/docs/pages/ShaderMaterial.html) | 自定义顶点/片元着色器与材质参数 |
| Three.js | [Points](https://threejs.org/docs/pages/Points.html)、[InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html) | 点云/粒子表现、共享几何实例化 |
| Unity | [Visual Effect Graph package manual](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@latest) | 节点式 GPU VFX 工作流和版本文档 |
| Unreal Engine | [Overview of Niagara Effects](https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-niagara-effects-for-unreal-engine) | Niagara 系统、发射器与模块 |
| Godot | [GPUParticles3D](https://docs.godotengine.org/en/stable/classes/class_gpuparticles3d.html) | GPU 粒子生命周期、发射器、Trail 属性 |
| Godot | [Particle shaders](https://docs.godotengine.org/en/stable/tutorials/shaders/shader_reference/particle_shader.html) | 自定义粒子着色器与粒子状态 |

## 对本知识库的取舍

- 本仓库的主轴是**实时游戏 VFX**：触发事件、空间关系、层次、参数、生命周期、性能和验收。
- Agent Skills、浏览器游戏和资产生成作为相邻知识，放在来源与工作流里，不让它们淹没特效内容。
- 先用离线 HTML 展示原创效果设计卡；GitHub Markdown 保存制作手册、提示词、来源与验证边界。
- 目前 12 张特效卡都是编辑整理的**原创设计配方**，尚未绑定某个具体项目验证；不能标成已复现。
- 未来展示可运行 VFX 时，把**技术方案/复现步骤**、**源代码许可**、**贴图/模型/声音许可**分别记录。

## 用户提供的 X 来源

- [double_burger_2 的原帖](https://x.com/double_burger_2/status/2128762823241277481)：已读取 X 官方嵌入摘要，主题是面向游戏开发 Agent 的 20 个开源仓库；长帖完整列表尚未读到。
- [chatgptastra 的原帖](https://x.com/chatgptastra/status/2125149607026102713)：官方摘要提及 3,500+ 可商用模型及 Three.js ES 模块；长帖完整链接尚未由官方接口读到，不能把摘要当作素材许可。
- [用户来源核查记录](user-sources.md)：记录实际读取范围，以及相关模型站 Polyfork 的独立许可核验。

## 定期重核清单

1. 仓库仍然存在、默认分支和 README 没有发生实质变化。
2. Star / Fork 只作为带日期的快照；有里程碑意义时才更新。
3. 根目录 LICENSE 和仓库中实际代码/媒体/资产的独立许可。
4. 运行命令、依赖、工具版本、密钥和付费服务。
5. 当前条目的验证状态是否能由环境、步骤、证据和已知问题支撑。
