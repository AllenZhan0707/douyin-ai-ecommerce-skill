# douyin-ai-commerce-skill (v2.0)

**安装提示：** 仓库名与 `SKILL.md` 中的 Skill 名称均为 `douyin-ai-commerce-skill`。下载解压后，请确保包含 `SKILL.md` 的文件夹名为 `douyin-ai-commerce-skill`（如带 `-main` 后缀，请去掉），再复制到客户端的 Skills 目录；保留 `references`、`examples`、`scripts` 和 `assets` 的相对位置。

**Installation note:** The repository and the skill name in `SKILL.md` are both `douyin-ai-commerce-skill`. After downloading and extracting, ensure the folder containing `SKILL.md` is named `douyin-ai-commerce-skill` (remove a `-main` suffix if present) before copying it into your client's Skills directory. Keep `references`, `examples`, `scripts`, and `assets` alongside it.

一套基于跨品类抖音爆量投放素材结构提炼的开源 **AI 带货脚本、分镜与 480p 草稿试跑 Skill**，同时支持 **AI UGC 真人种草/演示带货**、**AI 短剧剧情带货**，以及 **TikTok Shop（美区 / 东南亚）出海适配**。

把本 Skill 装进 **Codex / Claude Code / Antigravity** 等支持 Agent Skills 的工具后，只要输入 **「品名 + 价格带 + 核心卖点 + 站点（抖音 / TikTok Shop）+ 形态（UGC / 短剧）」**，就能一次产出定位、三级卖点分层、3 个前 3 秒黄金钩子、秒级分镜脚本、合规排雷表、结构化 `shots.json`，以及可通过自带零依赖 Python 脚本调用 **BytePlus Seedance 2.6 Flash / fal Kling 4.5** 先算账（`--dry-run`）再批量跑 480p 草稿与 `ffmpeg` 抽帧验收的完整工具链。

## v2.0 迭代更新（致谢社区实测反馈）

- **仓库名与 Skill 名彻底统一**：全仓库、文档与安装路径统一为 `douyin-ai-commerce-skill`（感谢 `@leaf_sanren` 源码排查提醒）。
- **补齐双渠道真实 API 单价表**：拆清 Kling 4.5 官方平台草稿价（约 `$0.014/秒`）与 `fal` / 公开 API 实测价（`$0.066/秒`），新增 BytePlus `Seedance 2.6 Flash` 480p（约 `$0.040/秒`）对照（感谢 `@AYi_AInotes` 核账指正）。
- **新增跨设备角色资产防丢规范**：新增 [assets/README.md](assets/README.md)，明确角色表与商品 3 图随业务项目独立备份，换电脑重装 Skill 不丢人设（感谢 `@chango141319` 反馈）。
- **新增可执行 480p 草稿脚本与抽帧验收工具**：新增 [scripts/generate_draft.py](scripts/generate_draft.py) 与 [examples/thermos-shots.json](examples/thermos-shots.json)，默认 `--dry-run` 先算清每一分钱，确认后再调 API 出 480p 草稿并自动抽 3 帧验收（回应 `@leaf_sanren`、`@jack_zhongjie` 建议）。
- **新增 TikTok Shop 出海适配模块**：新增 [references/tiktok-shop-adapt.md](references/tiktok-shop-adapt.md)，覆盖 AIGC/C2PA 红线、5 层美区扣费账本、英文语速与底部 370px 购物车安全区。

## 包含文件

```text
douyin-ai-commerce-skill/
├── SKILL.md                         # 核心执行流程与输出协议（含 v2.0 脚本门禁）
├── README.md                        # 中英双语安装、使用与脚本调用说明
├── LICENSE                          # MIT 开源协议
├── .gitignore                       # 排除 .DS_Store、API 密钥与本地输出目录
├── assets/
│   └── README.md                    # 角色表与商品 3 图跨设备持久化规范 + cast.json 模板
├── scripts/
│   └── generate_draft.py            # 零第三方依赖 Python CLI：先算账(--dry-run)再调 API 出 480p 草稿 + 抽帧验收
├── references/
│   ├── frameworks.md                # 8 套跨品类验证的爆量结构骨架
│   ├── hooks.md                     # 分级露品规则 + 9 大前 3-5 秒公式库 + 避雷清单
│   ├── selling-points.md            # 三级卖点分层与三条人性转化常识
│   ├── ai-video-prompts.md          # 3 图锁外观、角色表防丢、双渠道真实单价与分段提示词
│   ├── compliance.md                # 抖音带货合规红线与违禁词替换表
│   └── tiktok-shop-adapt.md         # TikTok Shop 美区/东南亚出海适配（AIGC红线、5层毛利、安全区）
└── examples/
    ├── complete-demo-thermos.md     # 完整示范：500ml 轻量保温杯 0-1 脚本与提示词
    └── thermos-shots.json           # 可直接喂给 scripts/generate_draft.py 的结构化分镜样例
```

## 安装方法

### 方式一：命令行一键安装（推荐）

```bash
npx skills add AllenZhan0707/douyin-ai-commerce-skill
```

### 方式二：手动复制到对应 Skills 目录

```bash
git clone https://github.com/AllenZhan0707/douyin-ai-commerce-skill.git
```

按你平时使用的 Agent 客户端，把整个 `douyin-ai-commerce-skill` 文件夹复制到对应 Skills 目录即可：

- **Codex**：`~/.codex/skills/douyin-ai-commerce-skill`
- **Claude Code**：`~/.claude/skills/douyin-ai-commerce-skill`
- **通用 Agent Skills**：`~/.agents/skills/douyin-ai-commerce-skill`

> **防丢提醒**：你的主角角色表和商品 3 图请放在自己的业务项目目录（如 `./my-sku-project/assets/`），**不要存进上述 Skill 安装目录**，换设备或重装更新 Skill 才不会丢失参考图。

## 快速调用示例

直接向你的 Agent 发送：

```text
用 douyin-ai-commerce-skill，我要带货的产品是【品名 / 价格带】，目标站点：【国内抖音 / TikTok Shop 美区】。
核心卖点：【卖点 1、卖点 2】。
常见顾虑：【买家最怕的点】。
形态选择：【AI UGC 演示 / AI 剧情短剧】。

先给我 3 个前 3 秒钩子和推荐模板；确认后再输出完整逐段分镜、黄字字幕、口播台词、合规自检结果、适配 Kling 4.5 / Seedance 2.6 Flash 的分段提示词，以及可直接喂给 scripts/generate_draft.py 的 shots.json。
```

## 480p 草稿脚本快速试跑（默认干跑，零扣费）

[scripts/generate_draft.py](scripts/generate_draft.py) 只用 Python 3 标准库（无需 `pip install` 任何第三方依赖），支持 `byteplus-seedance-flash`（480p 约 `$0.040/秒`）和 `fal-kling-45`（480p 约 `$0.066/秒`）：

```bash
# 第一步：默认干跑（不扣费，核对每一段时长、参考图状态与美元预估）
python3 scripts/generate_draft.py \
  --shots examples/thermos-shots.json \
  --provider byteplus-seedance-flash \
  --dry-run

# 第二步：核对预算无误后，配置环境变量并正式出 480p 草稿（自动下载 + ffmpeg 抽 3 帧验收）
export ARK_API_KEY="你的_BytePlus_ModelArk_Key"
python3 scripts/generate_draft.py \
  --shots examples/thermos-shots.json \
  --provider byteplus-seedance-flash \
  --execute \
  --extract-frames
```

使用 `fal` 通道跑 Kling 4.5 480p 草稿时，把 `--provider` 换成 `fal-kling-45` 并配置 `export FAL_KEY="你的_fal_Key"` 即可（参考图需为公网可访问 URL）。

## 开源说明

- 本仓库仅包含脱敏抽象后的通用内容结构、脚本模板与 AI 视频工程规范，不包含任何私人店铺数据、第三方付费报告全文或未核实的 GMV 截图。
- 欢迎提 PR 补充更多已脱敏的行业结构模板与视频模型适配参数。
- MIT License

## 详细使用说明

### 适用范围与准备

本 Skill 是供支持 Agent Skills 的 AI 客户端读取的 Markdown + Python 轻量工作流，用于把商品信息整理成抖音 / TikTok Shop 带货脚本、分镜、视频提示词，并通过可选脚本调用视频 API 生成 480p 试错草稿。脚本默认 `--dry-run` 不产生任何扣费，不会自动发布视频；正式剪辑、合规打标和投放仍需人工审核。

下载或克隆仓库后，请保留整个文件夹及其相对目录结构，再按上方安装方法复制到所用客户端的 Skills 目录。确保 `SKILL.md` 与 `references`、`examples`、`scripts`、`assets` 同级；安装位置和加载方式以客户端当前文档为准。

### 输入与调用

向 Agent 提供商品名、品类、目标站点（默认国内抖音，或 TikTok Shop 美区/英区/东南亚）、日常到手价与活动价，最多 2–3 个可用画面演示的核心卖点，以及买家最关心的 1–2 个问题。选择 AI UGC 种草/演示（建议 25–45 秒，美区 TikTok 建议 15–30 秒）或 AI 剧情短剧（建议 60–180 秒）。缺少信息时，Skill 优先追问最关键的两项。

可直接使用上方快速调用示例，并先要求三个开场钩子和推荐模板，确认后再生成完整分镜与 `shots.json`。完整的保温杯示例见 [examples/complete-demo-thermos.md](examples/complete-demo-thermos.md) 与 [examples/thermos-shots.json](examples/thermos-shots.json)。

### 工作流程与交付物

工作流依次确定目标人群、使用场景、情绪痛点和转化理由；将卖点分为成交、信任和催单三个层级并绑定可见动作；匹配结构模板；按分级露品规则设计三个不同角度的前 3–5 秒钩子；编写带时间段、机位、动作、口播、字幕及情绪转折的逐段分镜；最后进行合规自检、整理分段视频提示词与双渠道单价预估，并按需导出 `shots.json` 交给 `scripts/generate_draft.py` 先干跑算账再出 480p 草稿。

默认输出包括定位与卖点表、主选和备选模板、三个开场钩子、完整脚本、合规修改项，以及商品实拍锚点图清单、独立备份的角色表规范、视频提示词和抽帧验收清单。具体规则见 [SKILL.md](SKILL.md) 与 [references](references/)。

### 发布前检查

请核实商品规格、价格、效果及所有可验证的说法，不要虚构成交数据、销量、资质或品牌历史。参考合规资料检查用词、极限词和医疗承诺，并按平台要求标识 AI 生成内容（抖音勾选 AI 生成标识；TikTok Shop 必须开启 AIGC 披露开关并避开禁用人设）。先 `--dry-run` 核账、跑 480p 草稿和抽帧验收，再决定是否生成 1080p 终版。

## English

### Overview

`douyin-ai-commerce-skill` (v2.0) is an open-source Agent Skill for planning Douyin and TikTok Shop e-commerce scripts, storyboards, and segmented AI-video prompts, paired with a zero-dependency Python CLI (`scripts/generate_draft.py`) for dry-run cost estimation and 480p draft video generation via BytePlus ModelArk (`Seedance 2.6 Flash`) or `fal.ai` (`Kling 4.5 Preview`). It supports AI UGC-style demonstrations and AI short-drama formats. The script defaults to `--dry-run` (zero spend) and never auto-publishes; final editing, disclosure labeling, and ad launching always require human review.

### Contents

- [SKILL.md](SKILL.md): Inputs, six-step workflow, output protocol, and v2.0 dry-run/budget safety gates.
- [references/](references/): Frameworks, tiered opening hooks, selling-point hierarchy, dual-channel API pricing (`$0.014/s` official web draft vs `$0.066/s` fal API vs `$0.040/s` BytePlus Seedance 2.6 Flash 480p), compliance checks, and [tiktok-shop-adapt.md](references/tiktok-shop-adapt.md) for US/SEA TikTok Shop adaptation.
- [assets/README.md](assets/README.md): Project-level asset layout and `cast.json` template so character sheets and 3 product anchor photos are never wiped when reinstalling or switching devices.
- [scripts/generate_draft.py](scripts/generate_draft.py): Stdlib-only Python 3 CLI for `--dry-run` USD budget estimation, paid `--execute` 480p draft generation, and optional `--extract-frames` `ffmpeg` QC frame extraction.
- [examples/](examples/): Complete 500ml thermos demo (`complete-demo-thermos.md`) and runnable `thermos-shots.json`.
- [LICENSE](LICENSE): MIT license.

### Download and installation

Install with one command:

```bash
npx skills add AllenZhan0707/douyin-ai-commerce-skill
```

Or clone/download the repository and keep the entire `douyin-ai-commerce-skill` folder together (`SKILL.md`, `references`, `examples`, `scripts`, and `assets` at the same relative paths). Copy it into your client's Skills directory:

- Codex: `~/.codex/skills/douyin-ai-commerce-skill`
- Claude Code: `~/.claude/skills/douyin-ai-commerce-skill`
- General Agent Skills: `~/.agents/skills/douyin-ai-commerce-skill`

Keep your real product photos and character sheet in your own project workspace (not inside the installed Skills directory) so updates or device migrations do not erase your reference assets.

### Dry-run 480p draft check (zero cost)

```bash
python3 scripts/generate_draft.py \
  --shots examples/thermos-shots.json \
  --provider byteplus-seedance-flash \
  --dry-run
```

Set `ARK_API_KEY` (for `byteplus-seedance-flash`) or `FAL_KEY` (for `fal-kling-45`), replace placeholder URLs with public image URLs, and pass `--execute --extract-frames` only after confirming the printed USD estimate.

### Review before publishing

Verify product specifications, prices, effects, and factual claims. Do not invent sales figures, qualifications, or brand history. Follow platform AI disclosure rules (Douyin AI label / TikTok Shop AIGC toggle & prohibited persona rules). Always run `--dry-run`, inspect 480p draft frames, and confirm quality before rendering 1080p finals.
