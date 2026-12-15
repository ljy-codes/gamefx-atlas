# GameFX Atlas：任务状态

日期：2026-12-15（API 快照另保留采集时的系统时区偏移）

## 已确认事实

- 用户目标是整理 GitHub 上的 3D 游戏提示词、技术方案和实时特效知识，参考其 `ui-atlas`。
- 目标仓库 `ljy-codes/gamefx-atlas` 在初次核查时公开、无初始提交。
- `ui-atlas` 使用 Markdown + JSON 数据索引 + 离线 HTML 目录，适合跨项目检索与取用。
- 已通过 GitHub REST API 搜索与读取公开元数据，并核对关键上游 README 和许可；Star 快照保存在 `data/github-snapshot.json`。
- GitHub API 返回 `NOASSERTION` 不能视为仓库没有 LICENSE；关键项目已进一步读取根 LICENSE/RIGHTS 并纠正描述。
- 两个 X 来源已取得官方嵌入摘要；长帖截断范围、二次发现线索和 Polyfork 官网许可核验在 `knowledge/research/user-sources.md` 分别记录。

## 当前实现

- `index.html`、`web/app.js`、`web/styles.css`：离线特效浏览、搜索、筛选、排序、详情与复制提示词。
- `data/fx-cards.json`：12 张原创 VFX 设计配方；明确“未绑定具体引擎复现”。
- `knowledge/`：制作流程、资产流程、VFX 设计、工程实现模式、两个通用提示词、GitHub 调研、4 个来源案例与收录标准。
- `scripts/build_catalog.py`：从 JSON 生成 `web/catalog.js`。
- `scripts/check_docs.py`：本地文档链接、文件体积与生成数据一致性检查。
- `scripts/check_large_files.py`、`.githooks/`：提交 / 推送前只用元数据阻止超 300 MiB 文件。
- `README.md`、`CONTRIBUTING.md`：入口、使用与维护方式。

## 验证与待办

- [x] 文档 / 链接 / 生成目录一致性检查：`python scripts/check_docs.py` 通过，20 份文档、12 张卡片、35 个文件。
- [x] 桌面、移动端、离线直开浏览器功能检查：搜索、空结果、分类、排序、详情、复制、移动端菜单/筛选、`file://` 直开均通过；页面异常 0。
- [x] 大文件守卫正 / 负向检查：6 项 Python 测试通过；工作区元数据检查通过；阈值为 314,572,800 字节。
- [x] Git diff、提交、推送与远程文件核验：`origin/main` 当前为 commit `6a27533`；GitHub Actions `Validate knowledge base` 运行 `49486856443` 成功。

## 验证边界与风险

- CSS 缩略图是原创概念示意，不是运行中的游戏录屏。
- 外部仓库没有在本库环境全部安装或试玩；来源核验与复现、质量评价严格区分。
- 版权声明只记录上游公开表述；第三方资产、图片、音乐和提示词需各自核实。
- 本仓库尚未选择统一原创内容许可证。

## 下一步

完成实际检查并将具体结果更新到本文件。后续按同样字段新增真实引擎复现案例，保留环境、版本、操作步骤与证据。
