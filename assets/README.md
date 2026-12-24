# 跨设备防丢：商品 3 图与角色表资产目录规范

> **重要提醒**：请把实际业务用的角色参考图和商品实拍图保存在**你自己的商品项目文件夹**里（随 iCloud / 飞书云盘 / 私有 Git 仓库同步），**不要放进 `~/.claude/skills/douyin-ai-commerce-skill/` 安装目录**，否则重装或更新 Skill 时会把参考图清掉，换设备跑视频就会变脸。

## 推荐项目目录结构

```text
my-product-campaign/
├── assets/
│   ├── character_sheet.png     # 固定主角锚点图（自然光、保留真实皮肤纹理）
│   ├── product_front.jpg       # 商品图 1：正面全景（浅色桌面、自然光）
│   ├── product_detail.jpg      # 商品图 2：材质/接口/瓶盖/Logo 清晰细节
│   ├── product_hand.jpg        # 商品图 3：真人手持比例参照
│   └── cast.json               # 不可变身份标签清单（换模型/重抽时防偏移）
├── shots.json                  # Skill 输出的结构化分镜文件
└── output/
    ├── drafts/                 # 480p 草稿 mp4
    └── qc_frames/              # ffmpeg 自动抽取的关键验收帧
```

## `cast.json` 最小示例（锁死 2–3 个不可变特征）

```json
{
  "character_id": "commuter_female_01",
  "reference_image_url": "https://your-bucket.example.com/assets/character_sheet.png",
  "immutable_traits": [
    "28岁东亚女性，齐肩深棕色直发左侧三七分",
    "右眼角下方有一颗极浅小痣，自然轻微皮肤纹理、无过度磨皮",
    "固定穿搭：浅米色细针织圆领上衣，不戴夸张耳饰"
  ],
  "forbidden_changes": [
    "禁止改变发型发色",
    "禁止磨皮成网红滤镜脸",
    "禁止给商品增加参考图里不存在的 Logo、贴纸或配件"
  ]
}
```
