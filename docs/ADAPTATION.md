# Aster 适配说明

本仓库是 **Aster 星籽 1.25.0（versionCode 82）** 内置技能与知识库的内容镜像与适配版本。下面说明这些文件如何被应用读取、哪些地方为 Android 与 Aster 工具链改写过，以及如何修改后重新打包。

## 1. 数据流与文件位置

Aster 是纯 Java 的 Android 应用，不依赖第三方运行时。三个内容包以 Markdown 形式打进 APK 的 `assets/packs/`，首次启动或内容版本升级时由 `PackStore` 解压到应用私有目录：

| 位置 | 作用 |
|---|---|
| `app/src/main/assets/packs/pack_emil.zip` | Apple 设计与动效（37 篇） |
| `app/src/main/assets/packs/pack_matt.zip` | 应用设计与工程（113 篇） |
| `app/src/main/assets/packs/pack_nagi.zip` | 团队协作 · 派活方法（11 篇，Aster 适配版） |
| `app/src/main/assets/knowledge_catalog.json` | 知识库清单：包标题、简介、上游、`asset` 路径、`docCount`、`bytes` |
| `app/src/main/assets/skills_catalog.json` | 技能目录：3 个包 + 70 个技能（默认启用 10 个） |
| `tools/nagi_skills/` | Nagi 适配版的源文件（与 `packs/nagi-skills/` 内容一致） |
| `tools/build_nagi_pack.py` | Aster 侧的 Nagi 打包与目录生成脚本 |
| `core/PackStore.java` | 解压内容包、写目录、保留用户自定义；`VERSION = 3` |
| `core/SkillLibrary.java` | 技能解析、启用状态与 Nagi 斜杠命令映射 |
| `ui/SkillScreen.java` / `ui/SkillDetailScreen.java` | 技能页搜索、筛选、详情、编辑与「填入 /命令」 |
| `ui/TeamScreen.java` | 「我的 → 团队 · 派活」成员、权限与派活规矩 |
| `ui/ChatTab.java` | 输入框、斜杠命令展开与提示词注入 |

应用私有目录布局（`home` 为应用私有根目录）：

```text
home/
├── content_version.txt             # PackStore 写入的内容版本（当前 3）
├── knowledge/
│   ├── packs.json                  # 知识库目录副本
│   ├── emil-skills/                # 解压后的 37 篇
│   ├── matt-skills/                # 解压后的 113 篇
│   └── nagi-skills/                # 解压后的 11 篇
└── skills/
    ├── catalog.json                # 技能目录副本
    ├── files/
    │   ├── emil/                   # emil 技能文件
    │   ├── matt/                   # matt 技能文件
    │   └── nagi/                   # nagi 技能文件（含 references/）
    └── custom/                     # 用户在本机「编辑」后的自定义副本
        └── <pack>/<dir>/...
```

升级规则：`PackStore.VERSION` 改变时，内置包会重新解压并重建内置目录；`home/skills/custom/` 下的自定义版本不覆盖，用户自建知识库笔记也保留，原有技能开关状态保留。读取时自定义优先，界面、`skill_use`、`skill_file` 与系统提示词会同步显示自定义内容。

## 2. 内容包格式

- 每个包是一个 zip，根目录直接放 Markdown 文件，不套一层总目录。
- 技能是 `skills/<name>/SKILL.md`，可选同目录下 `references/*.md` 附件。
- `SKILL.md` 以 YAML frontmatter 开头：

```yaml
---
name: team
description: 把活派给团队里的其他模型当子代理，照用户的模型表挑人……用户说派活、组队、叫团队一起做、/team 时使用。
---
```

- `packs/emil-skills/` 与 `packs/matt-skills/` 保持上游快照：前者 `README.md`、`performance-cheatsheet.md`、`ui-cheatsheet.md`、`skills/`（33 个目录）、`LICENSE.md`；后者含 `docs/`、`skills/`（77 个目录项）、根目录说明与 `LICENSE.md`。
- `packs/nagi-skills/` 是 Aster 适配版：8 个 `SKILL.md`（`team`、`setup-team`、`grill`、`architect`、`prove-it`、`de-slop`、`tidy`、`checkup`）+ `prove-it/references/measure-text.md` + `de-slop/references/measure-text.md` + 双许可 `LICENSE.md`。
- **仅收 Markdown**：Aster 的内容包快照只包含 `.md`；`catalogs/skills_catalog.json` 中 `matt:wizard` 的 `template.sh` 与 `matt:setup-ts-deep-modules` 的 `dependency-cruiser.config.cjs` 是上游非 Markdown 附件，不在 1.25.0 的 zip 快照中，本仓库同样不收录（`tools/verify_repo.py` 会跳过这两项校验，`SKILL.md` 本体仍在）。

`catalogs/knowledge_catalog.json` 的每个包字段：

| 字段 | 含义 |
|---|---|
| `id` | 包 ID：`emil-skills` / `matt-skills` / `nagi-skills` |
| `title` / `subtitle` / `desc` | 界面显示用中文标题、副标题与一句简介 |
| `repo` / `url` | 上游仓库与链接 |
| `asset` | APK 内相对 assets 的 zip 路径，如 `packs/pack_nagi.zip` |
| `docCount` / `bytes` | zip 内全部 Markdown 的篇数与未压缩总字节数 |
| `enabled` | 是否默认提供 |

`catalogs/skills_catalog.json` 包含 `version`、`packs`（`id/title/subtitle/url/desc`）与 `skills` 列表。每个技能含 `id`（如 `nagi:team`）、`pack`、`dir`、`name`、`zh`、`group`、`desc`（中文触发词简介）、`orig`（上游原简介，最多 300 字）、`readme`（正文前 300 字）、`default`（是否默认启用）、`files`（`SKILL.md` 与附件相对路径）。

## 3. 为 Aster 改写的地方

### 3.1 知识与技能目录

- 3 个包的中文标题、简介、分组、触发词与 `orig` 对照是本仓库/Aster 侧整理的元数据；`packs/` 内的正文不改写成摘要。
- 系统提示词里原版简介截断从 80 字放宽到 160 字，保留上游触发短语（如「拷打我」「拿证据」「去 AI 味」）；`nagi` 8 个技能目录简介均包含用户会说的触发词与 `/命令`。

### 3.2 Nagi 技能：从桌面 CLI 到 Aster 工具

上游 `nagi-studio/skills` 假设桌面环境、命令行工具和别家子代理 CLI。Aster 适配版逐项改写如下：

| 上游做法 | Aster 适配 |
|---|---|
| 调用别家 CLI / 子代理命令 | 内置 `team_roster`（看成员、模型、擅长、不适合、评分、权限）+ `team_dispatch`（并行派 1–4 个任务，`read_only` 或 `workspace` 模式） |
| 成员表来自命令行探测或 `~/.claude/rules/team.md` | 成员表由「我的 → 团队 · 派活」页维护在 `team.json`；成员只能来自已配置的「模型通道」；每名成员可开关只读、动手、联网、知识库四项权限 |
| 桌面文件路径、shell 读写 | Aster 工作区工具（如 `list_files`、`read_file`、`copy_path`、`diff_files`），计划用 `todo_write`，向用户提问用 `ask_user` |
| 桌面浏览器/脚本截图验证 | `prove-it` / `de-slop` 在 Aster 里用应用测试、预览图、内置浏览器或用户真机截图；拿不到截图时明确说明，并逐条静态核对布局代码与主题变量；用 `references/measure-text.md` 量脚本绘制的文字 |
| 按桌面日志统计技能使用次数 | `checkup` 明确说明 Aster 没有命令行调用日志，**不编造「近 30 天调用次数」**，只做静态盘点 + 应用内真实状态，给出编号清单与可逆停用路径 |
| 5 档追问、方案模板、交差格式、拦截阶梯等流程 | 完整保留；8 个 `SKILL.md` 合计 404 行（上游约 395 行），逐节对应并补上 Aster 实际可执行的说明 |

`team` 与 `setup-team` 默认启用；其余 6 个首次用斜杠命令调用时自动启用并提示。子代理在 `read_only` 模式下工具层不授予写文件权限；在 `workspace` 模式下只允许读写工作区，不能询问用户、不能操控手机或浏览器、不能继续向下派活。

### 3.3 斜杠命令

`SkillLibrary.NAGI_COMMANDS` 与 `nagiCommandId` / `nagiCommandOf` / `expandNagiCommand` 负责识别：

| 命令 | 对应技能 ID |
|---|---|
| `/team` | `nagi:team` |
| `/setup-team` | `nagi:setup-team` |
| `/grill` | `nagi:grill` |
| `/architect` | `nagi:architect` |
| `/prove-it` | `nagi:prove-it` |
| `/de-slop` | `nagi:de-slop` |
| `/tidy` | `nagi:tidy` |
| `/checkup` | `nagi:checkup` |

- 大小写不敏感，支持命令后接空格或换行再接任务文本。
- 发送时保留用户原话与标题，并在消息末尾追加 `[技能指令] 请先调用 skill_use(name="nagi:...") ...`；技能未启用会自动启用并 toast。
- `/compact`、`/export` 原样保留，其他非 Nagi 命令不改写；生成中插话也带展开后的指令。
- 技能详情页有「对话里直接调用」卡与「填入 /命令」按钮；团队页、技能页上手文案同步提到 `/team`、`/setup-team`。

## 4. 修改、打包与校验

本仓库不保存 zip 二进制，所有内容以目录形式维护。重新打包到 Aster 项目：

```bash
# 1) 校验目录与 catalogs 的篇数、字节数是否一致
python3 tools/verify_repo.py

# 2) 生成三个 pack_*.zip 并写入 Aster assets（会覆盖同名文件）
python3 tools/build_packs.py /path/to/aster
```

`tools/build_packs.py` 使用确定性 zip 写入（固定 2026-12-26 00:00:00 时间戳、按路径排序、0644 权限、deflate 压缩），同一份目录重复打包得到相同字节；由于打包顺序与元数据可能与 APK 内现有 zip 不同，SHA-256 不一定逐字节相同，但解压后的 Markdown 内容一致。生成：

```text
<aster>/app/src/main/assets/packs/pack_emil.zip
<aster>/app/src/main/assets/packs/pack_matt.zip
<aster>/app/src/main/assets/packs/pack_nagi.zip
```

若改动导致 zip 中 Markdown 的篇数或未压缩字节数变化：

1. 同时更新本仓库 `catalogs/knowledge_catalog.json` 与 Aster 的 `app/src/main/assets/knowledge_catalog.json` 中对应 `docCount` / `bytes`；
2. 若新增、删除或改名了技能，同步更新两处的 `skills_catalog.json`（`desc` 触发词、`orig`、`readme`、`files`、`default`）；
3. 递增 Aster 的 `PackStore.VERSION`（当前 `3`），否则已安装用户不会重新解压内置包；
4. 在 Aster 仓库运行全量 `javac`、`CoreTest`、打包签名与预览生成，确认 `CoreTest` 中内容包断言（Nagi 11 篇 / 双许可 / references、8 技能关键流程与格式、目录触发词、8 个斜杠命令映射、自动启用、`/compact` 与 `/export` 不受影响等）全部通过。

Nagi 单技能改动流程：先改本仓库 `packs/nagi-skills/skills/<name>/SKILL.md`（以及需要时的 `references/measure-text.md`），再同步到 Aster 的 `tools/nagi_skills/<name>/`，运行 `tools/build_nagi_pack.py /path/to/nagi-studio-skills` 或直接用本仓库 `build_packs.py`；`skills_catalog.json` 中该技能的 `readme` 取正文前 300 字，改动后需手动更新或按 Aster 脚本重新生成。

## 5. 快照的验证情况与边界

- Aster 1.25.0 应用侧已完成：全量 `javac` 零 error；`CoreTest` 390 项全过；`apksigner verify` 通过；`aapt2 dump badging` 确认 versionCode 82 / versionName 1.25.0；预览图 15 屏；无新增第三方依赖或权限。
- 当前构建环境没有 Android 真机或模拟器；真机上的斜杠命令输入、自动启用 toast、技能详情「填入 /命令」、自定义覆盖等界面表现需要用户在手机上最终验收。
- 本仓库的 `tools/verify_repo.py` 只校验篇数/字节数与 catalogs 一致性，不替代 Aster 应用测试与真机验证。
- 有意不包含：模型网关、本地模型推理（如 AirLLM / OFM 类能力）、网页 AI 反代、桌面 CLI 工具、其他项目素材；这些不属于本内容仓库的范围。

## 6. 版本对应

| 仓库状态 | Aster 版本 | `PackStore.VERSION` | 内容 |
|---|---|---|---|
| 2026-12-26 | 1.25.0（versionCode 82） | 3 | 3 包 / 161 篇 / 70 技能；Nagi 高保真适配 + 8 个斜杠命令 |

Aster 仓库地址由维护者另行管理；本仓库只跟随已发布的 Aster 版本更新，不承诺与未发布分支同步。