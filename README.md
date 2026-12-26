# Aster 星籽 · 技能与知识库

为 **Aster 星籽**（Android 原生 AI 客户端）适配、整理并公开存放的技能与知识库。内容与 **Aster 1.25.0（versionCode 82）** 内置的 3 个内容包一致：共 **161 篇 Markdown**、**70 个技能**（默认启用 10 个）。2026-12-27 补充：Aster 1.26.0 已把 **Our Free Model（OFM）** 作为第三方「其他模型渠道」接入（不复制其代码），并在 `rlyy46` 下原样 fork 了上游仓库，见下文。全部以展开的 Markdown 存放，方便在 GitHub 上直接浏览、搜索、提 issue 或改成自己的版本。

> 这是 Aster 的内容与适配仓库，不是 Aster 应用源码仓库，也不是任何上游项目的官方仓库。上游作者与 Aster 没有隶属、合作或背书关系。

## 目录

| 目录 | 内容 | 篇数 | 上游来源 | 许可证 | Aster 适配 |
|---|---|---:|---|---|---|
| [`packs/emil-skills/`](packs/emil-skills/) | Apple 设计与动效 | 37 | [emilkowalski/skills](https://github.com/emilkowalski/skills) | MIT © 2026 Emil Kowalski | 保留上游原文，按 Aster 知识库/技能目录打包 |
| [`packs/matt-skills/`](packs/matt-skills/) | 应用设计与工程 | 113 | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT © 2026 Matt Pocock | 保留上游原文，按 Aster 知识库/技能目录打包 |
| [`packs/nagi-skills/`](packs/nagi-skills/) | 团队协作 · 派活方法 | 11 | [nagi-studio/skills](https://github.com/nagi-studio/skills) | MIT © 2026 Nagi Studio；`grill` 原版 © 2026 Matt Pocock（MIT） | **高保真重写为 Aster 适配版**：8 个 `SKILL.md` + 2 个 `references/measure-text.md` + 双许可 `LICENSE.md` |
| [`catalogs/`](catalogs/) | Aster 的知识库清单与技能目录 | — | 本仓库整理 | MIT | 供应用读取的 JSON 快照（`knowledge_catalog.json`、`skills_catalog.json`） |
| [`tools/`](tools/) | 校验与重新打包脚本 | — | 本仓库原创 | MIT | Python 3，无第三方依赖 |
| [`docs/ADAPTATION.md`](docs/ADAPTATION.md) | 适配说明 | — | 本仓库原创 | MIT | 包格式、目录结构、斜杠命令与升级规则 |
| [`docs/RELATED-PROJECTS.md`](docs/RELATED-PROJECTS.md) | 相关项目与引用 | — | 本仓库原创 | MIT | OFM（第三方网关预设 + 原仓库 fork）、EAC design world 等未复制内容的项目说明 |
| [`NOTICE.md`](NOTICE.md) | 开源说明与引用说明 | — | 本仓库原创 | MIT | 逐项来源、作者、许可证、改动与合规提示 |

## 在 Aster 里使用

- **内置内容**：Aster 1.25.0 安装或升级后自动把 3 个包解压到应用私有目录。知识库在「我的 → 知识库」，技能在「我的 → 技能」；技能页可以搜索、筛选、开关，点开可看详情。
- **直接调用 Nagi 技能**：在对话输入框输入 `/team`、`/setup-team`、`/grill`、`/architect`、`/prove-it`、`/de-slop`、`/tidy`、`/checkup`，可以带任务描述，例如 `/team 帮我审查这次改动`。`/team` 与 `/setup-team` 默认启用，其他技能首次用斜杠命令调用时会自动启用。
- **团队派活**：「我的 → 团队 · 派活」维护成员、模型、评分与四项权限（只读 / 动手 / 联网 / 知识库）；`/team` 让主 Agent 按这张表把只读调研、交叉审查或并行写代码派给团队成员。
- **自定义技能**：在技能详情右上角点「编辑」，改过的版本保存在 `home/skills/custom/<pack>/<dir>/...`，与内置文件分开；应用升级不会覆盖，可随时「恢复默认」。
- **知识库**：按包浏览 161 篇文档；`nagi-skills` 的每篇 `SKILL.md` 顶部有 YAML 简介，目录清单里的中文简介与触发词在 `catalogs/`。

> 实际界面文案与行为以安装的 APK 版本为准；内容包对应 v1.25.0，OFM 第三方渠道接入对应 v1.26.0。

## 其他模型渠道：Our Free Model（OFM）

- **定位**：Aster 1.26.0 在「模型通道 → ＋ 添加」和模型通道页新增「其他模型渠道（第三方 · 需先填写声明）」分区。`Our Free Model（OFM）` **只作为第三方 OFM 网关的 OpenAI 兼容预设**，Aster 没有内置、托管、运营或复制 OFM 的代码。
- **来源声明**：预设卡片、声明页和通道编辑页都会标明「此插件来自第三方项目 Our Free Model（OFM）」，并提供原仓库项目入口：<https://github.com/Ebony-Vinyl/dsh-our-free-model>。
- **必须手动填写声明**：进入预设前必须手动抄写声明原文，确认按钮才会亮起：**其他模型渠道与本产品无关，仅作为拓展，不承担风险责任**。未完成确认的 OFM 通道不会发起模型请求。
- **在手机上怎么连**：先在电脑上自行运行 OFM 网关（电脑本机默认 `http://127.0.0.1:18900/v1`）；手机连接电脑时把地址改成电脑的局域网 IP，并在 OFM 里打开「局域网访问」，API Key 填 OFM 页面显示的 Key（常见插件本地转发端口为 18899 / 18900，以 OFM 显示为准）。保存前点「从接口选择模型」拉取当前模型。
- **原仓库项目 fork**：<https://github.com/rlyy46/dsh-our-free-model> —— 由 `rlyy46` 账号原样 fork 自 `Ebony-Vinyl/dsh-our-free-model`，保留全部上游提交历史、`LICENSE` 与第三方声明，未改动代码；它与本内容仓库分开存放，不混入 `packs/`。

## 目录结构

```text
aster-skills/
├── README.md
├── LICENSE                     # 本仓库原创部分 MIT
├── NOTICE.md                   # 开源说明、引用说明、第三方致谢
├── LICENSES/                   # 第三方许可证单独全文
├── docs/
│   ├── ADAPTATION.md           # Aster 适配说明与如何重新打包
│   └── RELATED-PROJECTS.md     # OFM、EAC design world 等相关项目（未复制内容）
├── catalogs/
│   ├── knowledge_catalog.json  # 3 个知识库包 / 161 篇
│   └── skills_catalog.json     # 3 个包 / 70 个技能
├── packs/
│   ├── emil-skills/            # 37 篇（含 LICENSE.md）
│   ├── matt-skills/            # 113 篇（含 LICENSE.md、CREDITS.md）
│   └── nagi-skills/            # 11 篇（8 个技能 + 2 个参考附件 + LICENSE.md）
└── tools/
    ├── build_packs.py          # 生成 3 个 pack_*.zip，写入 Aster assets 目录
    └── verify_repo.py          # 校验目录篇数 / 字节数与 catalogs 一致
```

> 仓库只存文本，不放 `pack_*.zip` 二进制；Aster 构建时用 `tools/build_packs.py` 现场打包或直接复用应用仓库里的 zip。

## 快速校验与打包

```bash
# 校验篇数、字节数与 catalogs 一致
python3 tools/verify_repo.py

# 从本仓库重新生成 Aster 的三个 pack_*.zip（覆盖目标项目里的同名文件）
python3 tools/build_packs.py /path/to/aster
```

`build_packs.py` 会写入 `/path/to/aster/app/src/main/assets/packs/pack_emil.zip`、`pack_matt.zip`、`pack_nagi.zip`。若改动了 `catalogs/` 里的篇数或新增文档，还需同步修改 Aster 的 `PackStore.VERSION`（当前为 3）让升级后的应用重新解压。

## 上游快照与验证范围

- 数据口径：`emil-skills` 37 篇 / 413,492 字节；`matt-skills` 113 篇 / 677,499 字节；`nagi-skills` 11 篇 / 41,044 字节；合计 **161 篇 / 1,132,035 字节**。
- 三包的上游 `LICENSE.md` 原样保留在各自目录中；`nagi-skills/LICENSE.md` 同时包含 Nagi Studio 与 Matt Pocock（`grill`）两份 MIT 许可。
- 本仓库的适配与校验只针对 **Aster 1.25.0** 的包格式（`PackStore.VERSION = 3`）。Aster 后续版本若调整目录或目录字段，请以应用仓库为准。
- 适配中不包含：模型网关、本地推理、网页 AI 反代、桌面 CLI 工具；`emil-skills` 与 `matt-skills` 不做改写，只做原文快照与目录整理。

## 开源与引用

- **开源说明**：本仓库原创的文档、目录整理、适配改动与脚本以 MIT 许可发布（见 [LICENSE](LICENSE)）。第三方内容仍归原作者，遵循各自 MIT 许可；再分发时请保留对应版权与许可声明。详见 [NOTICE.md](NOTICE.md)。
- **引用说明**：上游仓库、作者、许可证、改动摘要与相关但未复制内容的项目（`Ebony-Vinyl/dsh-our-free-model`、其原样 fork `rlyy46/dsh-our-free-model`、`Ebony-Vinyl/EAC-design-world` 等）都列在 [NOTICE.md](NOTICE.md) 与 [docs/RELATED-PROJECTS.md](docs/RELATED-PROJECTS.md)。
- 请不要把上游作者或「Apple」「DeepSeek」等名称用于暗示官方认可；相关商标归各自权利人。

## 相关链接

- Aster 模型清单（仍在维护的单独仓库）：[rlyy46/aster-model-catalog](https://github.com/rlyy46/aster-model-catalog) —— Aster 的在线模型清单仍直接读取它，因此保留，不随旧仓库一起删除。
- OFM 原仓库项目原样 fork：[rlyy46/dsh-our-free-model](https://github.com/rlyy46/dsh-our-free-model)（forked from [Ebony-Vinyl/dsh-our-free-model](https://github.com/Ebony-Vinyl/dsh-our-free-model)）。
- 已清理的旧仓库：`mc-idea-forge`、`firefly-`、`zhalema`、`apkeditor`（已删除）；目前 `rlyy46` 账号保留本仓库、`aster-model-catalog` 与 OFM 原仓库的 fork `dsh-our-free-model`。
