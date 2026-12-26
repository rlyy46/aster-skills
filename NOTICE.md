# 开源说明与引用说明

本文件说明 `rlyy46/aster-skills` 的许可范围、第三方内容来源、Aster 做了哪些适配改动，以及相关但**未复制**进本仓库的项目。最后更新：2026-12-27，内容包对应 Aster 1.25.0（versionCode 82）的快照；新增 Aster 1.26.0 的 OFM 第三方渠道接入与原仓库 fork 说明。

## 1. 开源说明

### 1.1 本仓库原创部分

以下内容由 Aster 项目整理或编写，以仓库根目录 [LICENSE](LICENSE) 的 **MIT License** 发布（© 2026 rlyy46 and Aster contributors）：

- `README.md`、`NOTICE.md`、`docs/` 下的说明文档；
- `catalogs/knowledge_catalog.json`、`catalogs/skills_catalog.json` 中的中文标题、简介、分组、触发词与目录结构；
- `packs/nagi-skills/` 中对上游 `nagi-studio/skills` 的 Aster 适配改动（同时继续遵守上游 MIT 许可，见 2.3）；
- `tools/verify_repo.py`、`tools/build_packs.py`。

### 1.2 第三方内容

`packs/emil-skills/`、`packs/matt-skills/`、`packs/nagi-skills/` 的原始内容版权归各自上游作者所有，均按 **MIT License** 分发：

- 第三方内容**不是**本仓库原创，也不因放入本仓库而改成「仅本仓库 MIT」；再分发时必须保留原作者版权声明与 MIT 许可全文。
- 每个包内都保留上游的 `LICENSE.md`；`LICENSES/` 另存了便于复制的许可证全文。
- 你对第三方内容做出的修改、翻译或再分发，需自行遵守对应许可并标注改动，不得暗示原作者或 Aster 为你的版本背书。

### 1.3 使用限制与免责

- 本仓库按「现状」提供，不附带任何明示或暗示担保；因使用内容造成的损失由使用者自行承担。
- MIT 许可只授权版权相关权利，不授予商标、品牌名称或官方背书；`Apple`、`DeepSeek`、`Claude`、`Aster 星籽`、`Nagi Studio` 等名称仅用于指代，权利归各自权利人。
- 若你是权利人，认为某项署名、许可或引用有误，请在本仓库提 issue，我们会核对并更正或移除相关内容。

## 2. 内容来源与引用明细

### 2.1 `emil-skills`（Apple 设计与动效）

| 项目 | 内容 |
|---|---|
| 上游仓库 | <https://github.com/emilkowalski/skills> |
| 作者 / 版权 | Emil Kowalski，© 2026 Emil Kowalski |
| 许可证 | MIT（全文见 `packs/emil-skills/LICENSE.md`、`LICENSES/MIT-Emil-Kowalski.txt`） |
| 本仓库位置 | `packs/emil-skills/`，37 篇 Markdown，413,492 字节 |
| Aster 改动 | 原文内容与 `LICENSE.md` 保持 Aster 1.25.0 内置快照原样；只新增外层包结构与 `catalogs/` 里的中文索引/触发词 |
| 内容范围 | 界面设计与动效原则、动画审查、手势跟手、性能与实现配方等 |

### 2.2 `matt-skills`（应用设计与工程）

| 项目 | 内容 |
|---|---|
| 上游仓库 | <https://github.com/mattpocock/skills> |
| 作者 / 版权 | Matt Pocock，© 2026 Matt Pocock |
| 许可证 | MIT（全文见 `packs/matt-skills/LICENSE.md`、`LICENSES/MIT-Matt-Pocock.txt`） |
| 本仓库位置 | `packs/matt-skills/`，113 篇 Markdown，677,499 字节 |
| Aster 改动 | 原文内容与 `LICENSE.md` 保持 Aster 1.25.0 内置快照原样；只新增外层包结构与 `catalogs/` 里的中文索引/触发词 |
| 内容范围 | 应用架构、领域建模、TDD、排错、代码审查、PR 写作与需求拆解等 |

**附加致谢（随上游保留）**：`packs/matt-skills/skills/engineering/pr/CREDITS.md` 说明，`pr` 技能的 Summary 展示菜单（伪代码、调用树、组件树、文件树、Mermaid、diff）及放置建议来自 [Dex Horthy](https://github.com/dexhorthy) 的 [`show-me`](https://github.com/humanlayer/humanlayer) 技能，按上游原文保留。该 `CREDITS.md` 未被修改。

### 2.3 `nagi-skills`（团队协作 · 派活方法）

| 项目 | 内容 |
|---|---|
| 上游仓库 | <https://github.com/nagi-studio/skills> |
| 作者 / 版权 | Nagi Studio，© 2026 Nagi Studio；其中 `grill` 的原版版权 © 2026 Matt Pocock，思路参考其 `grilling`（MIT） |
| 许可证 | MIT（Nagi Studio 与 Matt Pocock 两份全文见 `packs/nagi-skills/LICENSE.md`、`LICENSES/MIT-Nagi-Studio.txt`、`LICENSES/MIT-Matt-Pocock-grill.txt`） |
| 本仓库位置 | `packs/nagi-skills/`，11 篇 Markdown，41,044 字节（8 个 `SKILL.md` + `prove-it/references/measure-text.md` + `de-slop/references/measure-text.md` + 双许可 `LICENSE.md`） |
| 上游版本 | 以 Aster 1.25.0 适配时使用的 `nagi-studio/skills` 快照为准（原始 8 个 `SKILL.md` 约 395 行） |
| Aster 改动 | **有改写**：8 个 `SKILL.md` 合计 404 行，保留上游流程、清单与交付格式，同时按 Aster 能力重写可执行部分（见下） |

**Aster 适配改动摘要**（MIT 允许修改与再分发，此处按许可标注改动）：

- 派活：把上游的桌面 CLI / 别家子代理命令改为 Aster 内置 `team_roster` 与 `team_dispatch`；成员来自「我的 → 团队 · 派活」维护的 `team.json`，每名成员支持只读、动手、联网、知识库四项权限；任务只允许 `read_only` 与 `workspace` 两种模式。
- 文件与工具体系：桌面路径改为 Aster 工作区的 `list_files` / `read_file` / `copy_path` / `diff_files` 等工具；计划写入用 `todo_write`；向用户提问用 `ask_user`；需要现查资料时用联网工具并核对官方来源。
- 手机环境与界面：`prove-it`、`de-slop` 的验证改为使用项目测试、真浏览器/预览或用户真机截图；拿不到截图时明确说明并做静态核对；新增两份 `references/measure-text.md` 供量脚本文字位置。
- 对话入口：对话里支持 `/team`、`/setup-team`、`/grill`、`/architect`、`/prove-it`、`/de-slop`、`/tidy`、`/checkup` 斜杠命令；「团队 · 派活」与「技能详情」有对应入口和使用说明。
- 应用内形态：`team`、`setup-team` 默认启用，其余首次调用自动启用；技能自定义副本保存在 `home/skills/custom/nagi/...`，不覆盖内置内容。

> 改动是在 Aster 应用内按自身工具链独立完成的；上游 Nagi Studio 并未审阅、也未必认可这些适配。对改写有疑问请对照上游原文与 `packs/nagi-skills/LICENSE.md`。

## 3. 相关但未复制进本仓库的项目

以下项目在需求讨论中被列为参考或相关生态，**本仓库没有复制它们的代码、技能或素材**，只做链接与引用记录。完整说明和许可证细节见 [docs/RELATED-PROJECTS.md](docs/RELATED-PROJECTS.md)。

| 项目 | 链接 | 许可证概况 | 本仓库是否包含其内容 |
|---|---|---|---|
| OFM（`dsh-our-free-model`） | 上游 <https://github.com/Ebony-Vinyl/dsh-our-free-model>；原样 fork <https://github.com/rlyy46/dsh-our-free-model> | 自有代码 MIT；内含第三方组件 GPL-3.0、AGPL-3.0-only、Apache-2.0 等（fork 保留全部上游许可文件） | **否**（本仓库不复制；仅链接并在 Aster 1.26.0 作为第三方网关预设接入） |
| EAC design world | <https://github.com/Ebony-Vinyl/EAC-design-world> | 仓库自身 AGPL-3.0-or-later；内嵌 OpenDesign 等混合许可素材，含个别不可再分发参考 | **否** |
| OpenDesign（EAC 内嵌的源内容库） | <https://github.com/nexu-io/open-design> | 上游包 Apache-2.0，条目各自标注 MIT / Apache-2.0 / CC-BY-4.0 等 | **否** |

Aster 1.26.0 没有复制 OFM 的代码，只新增第三方「其他模型渠道」预设 `Our Free Model（OFM）`：用户在应用内必须手动填写声明「其他模型渠道与本产品无关，仅作为拓展，不承担风险责任」并看到「此插件来自第三方项目 Our Free Model（OFM）」和原仓库入口后，才能配置自己运行的 OFM 网关。`rlyy46/dsh-our-free-model` 是对原仓库的原样 fork，保留上游提交历史、LICENSE 与第三方声明，未改动代码，也不把任何 OFM 文件搬进本仓库。如果你希望把 OFM 或 EAC 的部分技能/模板适配进来，需要单独确认范围并逐项核对许可证；当前版本不包含它们。

## 4. 引用与再分发的正确做法

- 引用某个包时，请同时给出：上游仓库链接、作者、许可证、以及本仓库链接（如果你使用的是 Aster 适配版）。
- 再分发 `packs/` 内文件时，保留原 `LICENSE.md` 或 `LICENSES/` 对应全文；如改动了 Nagi 技能，按 MIT 要求在文件中注明已修改。
- 不要移除 `catalogs/` 中 `repo`、`url` 字段上游链接，也不要把第三方内容宣称为自己原创。
- 不建议把 OFM/EAC 的文件直接复制到本仓库或 Aster 源码；OFM 通过原样 fork `rlyy46/dsh-our-free-model` 单独保存，Aster 只做独立实现的兼容网关预设与声明确认。如需引入其他内容，先阅读其 `LICENSE`、`THIRD_PARTY_NOTICES.md`、`PROVENANCE.json` 等文件，并逐项记录来源与许可。

## 5. 版本记录

- **2026-12-26**：建立仓库，收录 Aster 1.25.0 的 3 个内置内容包（161 篇）与 70 个技能目录；补充开源说明、引用说明与 OFM/EAC 相关项目说明。
- **2026-12-27**：补充 Aster 1.26.0 的 OFM 第三方「其他模型渠道」接入说明（不复制代码、必须手动填写免责声明）与 `rlyy46/dsh-our-free-model` 原样 fork 记录。
