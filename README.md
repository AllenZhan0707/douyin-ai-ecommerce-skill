# douyin-ai-commerce-skill

**安装提示：** 仓库名与 `SKILL.md` 中的 Skill 名称均为 `douyin-ai-commerce-skill`。下载解压后，请确保包含 SKILL.md 的文件夹名为 `douyin-ai-commerce-skill`（如带 `-main` 后缀，请去掉），再复制到客户端的 Skills 目录；保留 references 和 examples 的相对位置。

**Installation note:** The repository and the skill name in `SKILL.md` are both `douyin-ai-commerce-skill`. After downloading and extracting, ensure the folder containing SKILL.md is named `douyin-ai-commerce-skill` (remove a `-main` suffix if present) before copying it into your client's Skills directory. Keep references and examples alongside it.

一套基于跨品类抖音爆量投放素材结构提炼的开源 **AI 带货脚本与分镜 Skill**，同时支持 **AI UGC 真人种草/演示带货** 与 **AI 短剧剧情带货**。

把本 Skill 装进 **Codex / Claude Code / Antigravity** 等支持 Agent Skills 的工具后，只要输入 **「品名 + 价格带 + 核心卖点 + 形态（UGC / 短剧）」**，就能一次产出定位、三级卖点分层、3 个前 3 秒黄金钩子、秒级分镜脚本、合规排雷表，以及可直接喂给 **Kling 4.5 / Muse Video 2 / MAGI-2** 的分段视频提示词与验收清单。

## 包含文件

```text
douyin-ai-commerce-skill/
├── SKILL.md                         # 核心执行流程与输出协议
├── README.md                        # 安装与使用说明
├── LICENSE                          # MIT 开源协议
├── references/
│   ├── frameworks.md                # 8 套跨品类验证的爆量结构骨架
│   ├── hooks.md                     # 前 3-5 秒黄金开篇公式库 + 避雷清单
│   ├── selling-points.md            # 三级卖点分层与三条人性转化常识
│   ├── ai-video-prompts.md          # 3 图锁外观、角色表、视听规范与分段提示词
│   └── compliance.md                # 抖音带货合规红线与违禁词替换表
└── examples/
    └── complete-demo-thermos.md     # 完整示范：500ml 轻量保温杯 0-1 脚本与提示词
```

## 安装方法

按你平时使用的 Agent 客户端，把整个 `douyin-ai-commerce-skill` 文件夹复制到对应 Skills 目录即可：

- **Codex**：`~/.codex/skills/douyin-ai-commerce-skill`
- **Claude Code**：`~/.claude/skills/douyin-ai-commerce-skill`
- **通用 Agent Skills**：`~/.agents/skills/douyin-ai-commerce-skill`

## 快速调用示例

直接向你的 Agent 发送：

```text
用 douyin-ai-commerce-skill，我要带货的产品是【品名 / 价格带】。
核心卖点：【卖点 1、卖点 2】。
常见顾虑：【买家最怕的点】。
形态选择：【AI UGC 演示 / AI 剧情短剧】。

先给我 3 个前 3 秒钩子和推荐模板；确认后再输出完整逐段分镜、黄字字幕、口播台词（按 5.5-6.5 字/秒卡时长）、合规自检结果，以及适配 Kling 4.5 / Muse Video 2 的分段视频提示词和抽帧检查清单。
```

## 开源说明

- 本仓库仅包含脱敏抽象后的通用内容结构、脚本模板与 AI 视频工程规范，不包含任何私人店铺数据、第三方付费报告全文或未核实的 GMV 截图。
- 欢迎提 PR 补充更多已脱敏的行业结构模板与视频模型适配参数。
- MIT License

## 详细使用说明

### 适用范围与准备

本 Skill 是供支持 Agent Skills 的 AI 客户端读取的 Markdown 工作流，用于把商品信息整理成抖音带货脚本、分镜和视频提示词。它本身不生成视频，也不会自动发布；实际生成、剪辑和投放需使用相应工具并人工审核。

下载或克隆仓库后，请保留整个文件夹及其相对目录结构，再按上方安装方法复制到所用客户端的 Skills 目录。确保 SKILL.md 与 references、examples 同级；安装位置和加载方式以客户端当前文档为准。

### 输入与调用

向 Agent 提供商品名、品类、日常到手价与活动价，最多 2–3 个可用画面演示的核心卖点，以及买家最关心的 1–2 个问题。选择 AI UGC 种草/演示（建议 25–45 秒）或 AI 剧情短剧（建议 60–180 秒），并可指定 Kling 4.5、Muse Video 2 或 MAGI-2。缺少信息时，Skill 优先追问最关键的两项。

可直接使用上方快速调用示例，并先要求三个开场钩子和推荐模板，确认后再生成完整分镜。完整的保温杯示例见 [examples/complete-demo-thermos.md](examples/complete-demo-thermos.md)。

### 工作流程与交付物

工作流依次确定目标人群、使用场景、情绪痛点和转化理由；将卖点分为成交、信任和催单三个层级并绑定可见动作；匹配结构模板；设计三个不同角度的前 3–5 秒钩子；编写带时间段、机位、动作、口播、字幕及情绪转折的逐段分镜；最后进行合规自检并整理分段视频提示词。

默认输出包括定位与卖点表、主选和备选模板、三个开场钩子、完整脚本、合规修改项，以及商品实拍锚点图清单、角色表、视频提示词和抽帧验收清单。具体规则见 [SKILL.md](SKILL.md) 与 [references](references/) 中的框架、钩子、卖点、合规及视频提示词资料。

### 发布前检查

请核实商品规格、价格、效果及所有可验证的说法，不要虚构成交数据、销量、资质或品牌历史。参考合规资料检查用词、极限词和医疗承诺，并按平台要求标识 AI 生成内容。先低成本草稿和抽帧验收，再决定是否生成高分辨率版本；实际结果受所用模型和产品素材影响。

## English

### Overview

douyin-ai-commerce-skill is a Markdown-based Agent Skill for planning Douyin e-commerce scripts, storyboards and AI-video prompts. It supports AI UGC-style product demonstrations and AI short-drama formats. It is an instruction package, not a video generator or an automatic publishing tool; generation, editing and publication require separate tools and human review.

### Contents

[SKILL.md](SKILL.md) defines the inputs, six-step workflow, output order and restrictions. The [references](references/) folder contains frameworks, hooks, selling-point guidance, compliance checks and AI-video prompt guidance. [examples/complete-demo-thermos.md](examples/complete-demo-thermos.md) is a complete thermos example. [LICENSE](LICENSE) contains the MIT license.

### Download and installation

Download or clone the repository and keep the entire folder together. SKILL.md, references and examples must remain at the same relative paths. Copy the folder into the Skills directory used by your client, for example:

For Codex, use `~/.codex/skills/douyin-ai-commerce-skill`. For Claude Code, use `~/.claude/skills/douyin-ai-commerce-skill`. For a general Agent Skills directory, use `~/.agents/skills/douyin-ai-commerce-skill`.

Check your client's current documentation for its supported skill location and loading procedure. Access to a private repository also requires the appropriate GitHub permission.

### Input and example request

Give the agent the product name, category, regular and promotional prices, up to 2–3 concrete selling points that can be demonstrated visually, and 1–2 common customer concerns. Choose AI UGC demonstration (suggested 25–45 seconds) or AI short drama (suggested 60–180 seconds), and optionally specify Kling 4.5, Muse Video 2 or MAGI-2. When information is missing, the skill asks for the two most important missing items first.

Example: “Use douyin-ai-commerce-skill for [product and price]. Selling points: [1, 2]. Customer concern: [concern]. Format: [UGC demonstration or short drama]. First propose three opening hooks and a template; after I choose, prepare the full storyboard, compliance review and segmented video prompts.”

### Workflow and outputs

The skill defines the audience, usage scenario, emotional pain point and reason to buy; separates selling points into conversion, trust and closing tiers and ties them to visible actions; selects a structure; creates three opening hooks; writes a timed, shot-by-shot script with camera, action, dialogue, subtitles and emotional turns; then checks compliance and prepares video prompts.

The default output includes a positioning statement and selling-point table, a primary and backup framework, three hooks, the complete storyboard, suggested compliance revisions, product-photo anchor list, character sheet, segmented prompts and a frame-sampling acceptance checklist. See SKILL.md and the references for the detailed rules.

### Review before publishing

Verify product specifications, prices, effects and other factual claims. Do not invent sales figures, qualifications or brand history. Review wording and platform rules, including AI-generated-content labels. Use a low-cost draft and frame checks before deciding on a high-resolution render. Results depend on the agent, video model and product materials used.
