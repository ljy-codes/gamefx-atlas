# 知识条目字段

新增提示词、案例、Skill、工具或 VFX 配方时，至少记录以下信息。暂缺字段写 `未核实`，不要推测补齐。

```yaml
id: "CASE-3D-001"
title: "条目标题"
type: "prompt | case | skill | tool | benchmark"
status: "collected | source-verified | pending-reproduction | reproduced | playtested | archived"
category:
  - "threejs"
  - "action"
engine: "Three.js"
genre: "third-person action"
source:
  repository: "https://github.com/owner/repo"
  original_post: "原作者原帖；没有则写 null"
  demo: "可试玩地址；没有则写 null"
prompt: "完整提示词位置或出处；未经许可不要整段复制"
author: "作者/团队；未核实时写 unknown"
stars_snapshot:
  count: null
  checked_at: "YYYY-MM-DD"
license:
  code: "MIT | Apache-2.0 | CC0 | unknown"
  assets: "分别列出或标记未核实"
requirements:
  tools: []
  paid_services: []
reproduction:
  environment: "OS、浏览器、运行时/引擎版本"
  commands: []
  result: "尚未运行"
playtest:
  steps: []
  result: "尚未试玩"
  evidence: []
limitations: []
tags: []
```

## 标识符约定

- `PROMPT-3D-NNN`：提示词/提示词模板
- `CASE-3D-NNN`：项目案例
- `SKILL-3D-NNN`：Agent Skill / 工作流
- `TOOL-3D-NNN`：独立开发工具或引擎扩展
- `BENCH-3D-NNN`：评测、自动试玩和质量基准
- `FX-NNN`：实时特效配方卡 ID，维护在 `data/fx-cards.json`

数字递增且不复用。条目标题可中英双语；源项目名称和专有术语保留原文。

## VFX 配方卡 JSON 字段

VFX 浏览页使用以下结构。编辑 `data/fx-cards.json` 后运行 `python scripts/build_catalog.py` 更新浏览页目录。

```json
{
  "id": "FX-013",
  "title": "中文标题",
  "englishTitle": "English title",
  "category": "玩法事件类别",
  "event": "明确的玩法触发事件",
  "techniques": ["网格 / 几何", "粒子"],
  "engines": ["Three.js", "Unity", "Unreal", "Godot"],
  "complexity": 1,
  "visual": "burst",
  "accent": "orange",
  "summary": "一句话说明玩家应读懂什么",
  "recipe": ["具体的实现步骤与选择理由"],
  "parameters": ["可调参数"],
  "pitfalls": ["已知失败方式"],
  "acceptance": ["可实际检查的验收条件"],
  "prompt": "可迁移的 Agent 实现任务",
  "sources": [
    {"label": "来源标题", "url": "https://官方文档或原始仓库链接"}
  ],
  "status": "原创设计配方；未绑定引擎复现"
}
```

`techniques` 建议优先复用现有受控词表，以保持侧边栏筛选聚合度：`粒子`、`材质 / Shader`、`网格 / 几何`、`轨迹 / 残影`、`时序控制`、`表面交互`、`光照与屏幕`、`事件与音频`。

`visual` 与 `accent` 是浏览页支持的展示样式名称，不是技术分类。当前 `scripts/build_catalog.py` 校验 `visual` 属于 `arc / burst / charge / lightning / pickup / projectile / puff / ring / shield / trail / ultimate`，`accent` 属于 `blue / coral / cyan / gold / green / orange / red / sand / violet`；新增展示样式时需同步维护 `web/styles.css` 与校验白名单。每张卡片至少附一个与 API、工作流、原始案例或本库检查标准有关的来源。
