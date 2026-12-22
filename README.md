# douyin-ai-commerce-skill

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
