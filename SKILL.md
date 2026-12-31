---
name: resource-radar
description: "资源雷达 Resource Radar：自托管的福利聚合服务（116 个源、AI 二审、获取方式分级），或接入已部署实例用 Bot API 拉精选福利/免费额度/限免游戏。要部署、要接 API、要找「今天有什么白嫖」时用。"
metadata:
  version: "today.1"
  today:
    category: finance
    include_in_prompt: [interaction, execution]
allowed-tools: "Read, Write, Bash, WebFetch"
---

# resource-radar（Today 改造版 · 上游 freebie-radar / Resource Radar）

上游：[ZiChuanLan/Resource-radar](https://github.com/ZiChuanLan/Resource-radar)（原 `freebie-radar`，MIT）。
它是**要自己部署的服务**（Node 22.5+ / Docker），不是装上就能跑的纯脚本——下面两种用法，按 yeye 有没有已部署实例来选。

## 何时用 / 何时不用

- **用**：想搭一个自己的福利聚合站（116 源定时采集 → AI 过滤假福利 → 分为 free / lottery / trial / promo → Telegram 推送）。
- **用**：已经有实例（`RADAR_URL` + `RADAR_BOT_TOKEN`），要拉「今天精选」「免费额度」「限免游戏」。
- **用**：只想知道「免费/好价信息源有哪些」→ 看 `references/data-sources.md`。
- **不用**：没有服务器也不想部署，只想一次性找好价 → 用 `zhao-yang-mao` 技能。
- **不用**：让 AI 自动注册/绑卡/领兑换码——雷达本身「只聚合不领取」，本技能同样不代劳。

## 两种用法

### A. 接入已部署实例（只读为主，先看有没有）

```bash
export RADAR_URL=https://你的雷达地址
export RADAR_BOT_TOKEN=frbot_xxx      # 在雷达网页「我的 → 个人 Bot 接入」自己签发
python3 scripts/radar.py items --limit 10 --personal   # 拉精选（sort=score）
python3 scripts/radar.py items --json                  # 原始 JSON
python3 scripts/radar.py prefs                         # 偏好画像
```

- 发完日报可回传曝光：`python3 scripts/radar.py exposures --kind daily --ids 101,102`
- 聊天里说了「收藏/不想看」可回传：`python3 scripts/radar.py feedback --item 101 --action star|hide|open`
- 接口字段与参数：`references/bot-integration.md`（limit 1–100；`since` 增量；`sort=id` 用 `after` 翻历史；`sort=score` 用 `offset` 0–500）。
- 每个 token 120 次/分钟（合并计数），超限 429。

### B. 自己部署（需要一台机器 + Docker，或 Node 22.5+ / pnpm）

- **照着 AI 部署 prompt 走**：`references/ai-deploy.md`（2 核 1G 起；跑在 `127.0.0.1:8788`；验收 `curl /health` 返回 ok:true）。
- 完整步骤 / 环境变量 / 反代 / 升级：`references/deploy.md`；没有 VPS：`references/deploy-no-vps.md`。
- 必设：`ADMIN_TOKEN`（24 位随机串）；不设就别把端口暴露公网。
- 可选：AI 引擎（任意 OpenAI 兼容端点，网页里热配置，`references/ai.md`）；Telegram 推送（`references/push.md`）；Webhook（`references/webhook-integration.md`）。
- 国内少数站点要靠登录 Cookie / FlareSolverr：`references/login-sites.md`；安全建议：`references/security.md`。
- **部署涉及对外开端口、花钱（服务器/API）→ 先把方案给 yeye 过目，不自己动手。**

## 关键字段（`/api/bot/items` 每条的 12 个核心字段）

`id` · `title` · `url` · `category` · `obtain` · `score` · `expires_at` · `image_url` · `codes` · `ai_reason` · `source` · `published_at`

**`obtain` 获取方式分级**（`references/obtain.md`）：`free` 点开就领 · `conditional` 要回帖/转发/实名/绑卡 · `lottery` 抽奖 · `trial` 试用到期收费 · `promo` 商家引流 · `paid` 要实付。
报给 yeye 的默认口径：**只推 `obtain=free`**，其它明确标出类别和附加条件（要绑卡/实名/抽奖的不含糊）。

## Today 适配与红线

- 现在**没有已部署实例**：`RADAR_URL` 未设时 `scripts/radar.py` 会直接报缺变量，不会瞎连。
- 想起定时巡检：用 Today 的 **`CronCreate`**（上游文档里的 `automation_update` 是别的客户端工具）；先问频率与时间窗，再建。
- 红线：不替 yeye 登录/注册/绑卡/领兑换码；不把 token 写进日志或仓库；不擅自对外开端口。
- 2026-12-30 实测：`scripts/radar.py` 用本地 mock 服务跑通 5 个子命令（items / --json / prefs / exposures / feedback）；真实实例未测（本地无实例）。

## 路由表

| 想干什么 | 看哪 |
|---|---|
| 接 Bot API（token、端点、字段） | `references/bot-integration.md`、`references/upstream-skill.md` |
| 快速接上（Muse 示例） | `references/muse-quickstart.md` |
| 一键部署 prompt | `references/ai-deploy.md` |
| 完整部署 / 配置 / 升级 | `references/deploy.md`、`references/deploy-no-vps.md` |
| 有哪些源（116 个） | `references/data-sources.md` |
| 功能总览 | `references/features.md` |
| AI 审核 / 分级 / 推送 / 安全 | `references/ai.md`、`obtain.md`、`classification.md`、`push.md`、`security.md`、`webhook-integration.md`、`login-sites.md` |
