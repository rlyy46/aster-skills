# 相关项目与引用说明

本页记录在讨论「Aster 技能与知识库仓库」时提到的其他项目，以及为什么它们**没有被复制**进本仓库。这里的链接只是引用与致谢，不代表本仓库包含其代码、技能或素材，也不代表这些项目的作者与 Aster 有任何合作或背书关系。

> 本页只做人肉核对后的概述；各项目的具体条款以其仓库内的 `LICENSE`、`THIRD_PARTY_NOTICES.md`、`PROVENANCE.json`、`docs/acknowledgements.md` 等为准。

## 1. Ebony-Vinyl / dsh-our-free-model（OFM）

- 仓库：<https://github.com/Ebony-Vinyl/dsh-our-free-model>
- 它是什么：一个本地免费模型网关 / DeepSeek Harness 插件，让多个工具共用一套模型配置，可接入免费模型、已有账号或自己的 API Key；提供桌面安装包、独立本地服务和 DSH 插件安装方式。
- 许可证情况（据其仓库说明）：
  - 根 `LICENSE` 的 MIT 覆盖 OFM 自己编写的代码；
  - 仓库内含第三方组件，保留各自条款，例如 `free-claude-code`（AGPL-3.0-only）、`opencode2api`（GPL-3.0）、`rtk`（CLI Apache-2.0 / engine BUSL-1.1）、`dsh-providers-hub`（MIT）、`models.dev`（MIT）、`sst/opencode`（MIT）、Magpie（MIT）等；
  - 详细清单见 OFM 的 `LICENSES/README.md`、`LICENSES/PROVENANCE.md` 与 `docs/acknowledgements.md`。
- **本仓库是否包含 OFM 内容**：否。没有复制 OFM 的代码、文档、配置或第三方组件。
- 如果以后要参考它的思路：只借鉴「本地网关 / 多工具共用配置」这类功能方向，用 Aster 自己的技术栈独立实现；不要复制 AGPL/GPL 代码，也不要直接把其第三方组件打包进公开仓库。

## 2. Ebony-Vinyl / EAC-design-world

- 仓库：<https://github.com/Ebony-Vinyl/EAC-design-world>
- 它是什么：给 DeepSeek Harness 用的本地视频制作与设计工作室插件（当前 README 标注 v0.7.0 开发预览版），包含设计内容库、模板选择、分镜、视频录制、配音配乐、字幕编码、时间线编辑和右侧作品画布等；同时可独立运行本地工作台。
- 许可证情况（据其仓库说明）：
  - 项目自有代码：**AGPL-3.0-or-later**；
  - 第三方内容保留各自条款，不因放入该仓库而变更。其 `vendor/open-design/` 来自 [nexu-io/open-design](https://github.com/nexu-io/open-design)（包版本 0.25.1 快照，上游包 Apache-2.0），`PROVENANCE.json` 记录各条目的独立许可为 MIT 431 / Apache-2.0 288 / CC-BY-4.0 144 / Original X post 2；其中两项仅有原始社交帖子来源、没有标准许可，被标记为不可再分发参考；
  - 另有 `mg-styles-15`（MIT）、本地 `motion-promo-film` 参考素材（其维护者说明不构成对所有构成素材的再分发授权）、可选 `Motion Web`（CC BY-NC 4.0）与 `Onetake`（PolyForm Noncommercial 1.0.0，非商用，不纳入发布包）等；
  - 详见 EAC 的 `THIRD_PARTY_NOTICES.md`、`docs/open-design-integration.md`、`vendor/open-design/PROVENANCE.json` 与 `vendor/open-design/UPSTREAM-LICENSE.txt`。
- **本仓库是否包含 EAC 或 OpenDesign 内容**：否。没有复制其代码、865 项 OpenDesign 内容、Shotcraft 镜头、MG STYLES、模板、预览图、视频或其他素材。
- 如果以后要适配其中的设计/技能内容：需要逐项核对许可证并保留作者、来源和许可文本；AGPL 自有代码不能直接搬进 MIT 内容的公开仓库；两项不可再分发参考与 PolyForm 非商用素材不能混入公开分发包；CC-BY 条目需保留署名与来源。当前版本选择不做这件事，只保留链接和说明。

## 3. 相关上游（已包含在本仓库 `packs/`）

以下三个上游是本仓库实际收录的内容来源，详细署名、许可全文与改动说明见 [NOTICE.md](NOTICE.md) 与各包内 `LICENSE.md`：

| 项目 | 仓库 | 许可 | 本仓库收录方式 |
|---|---|---|---|
| Emil Kowalski · skills | <https://github.com/emilkowalski/skills> | MIT © 2026 Emil Kowalski | `packs/emil-skills/`，37 篇原文快照 |
| Matt Pocock · skills | <https://github.com/mattpocock/skills> | MIT © 2026 Matt Pocock | `packs/matt-skills/`，113 篇原文快照；保留 `CREDITS.md` 对 Dex Horthy `show-me` 的致谢 |
| Nagi Studio · skills | <https://github.com/nagi-studio/skills> | MIT © 2026 Nagi Studio；`grill` 原版 © 2026 Matt Pocock（MIT） | `packs/nagi-skills/`，8 个技能高保真改写为 Aster 适配版 + 2 个参考附件 |

## 4. 为什么把 OFM / EAC 单独列在这里

- 两者主要是**应用 / 插件 / 模型网关 / 设计内容库**，不是轻量的 Markdown 技能与知识库包；直接整仓复制会和它们自身的许可证、依赖、构建系统及素材授权绑在一起。
- EAC 的 OpenDesign 内容涉及分条目许可、不可再分发参考与非商业素材；OFM 内含 GPL/AGPL 等第三方组件。把它们直接放进一个 MIT 内容仓库会让许可边界变得混乱。
- 本仓库的目标是「适配 Aster 的纯文本技能与知识库」；如需引入其中某些条目，建议单独开 issue 或新仓库逐项处理，而不是混入当前快照。

## 5. 引用格式建议

引用本仓库或其中内容时，可以写成：

```text
技能与知识库来自 rlyy46/aster-skills（Aster 星籽适配版）
上游：emilkowalski/skills（MIT © 2026 Emil Kowalski）、
mattpocock/skills（MIT © 2026 Matt Pocock）、
nagi-studio/skills（MIT © 2026 Nagi Studio；grill 原版 © 2026 Matt Pocock）
```

相关但未包含的项目请直接引用其官方仓库链接，不要暗示其与 Aster 有官方关联。