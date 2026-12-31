# today-resource-radar

```yaml
skill: resource-radar
repo: https://github.com/AlibabaDamo888/today-resource-radar
for: Today (todayai.cn) local skill
category: finance
what: "资源雷达 Resource Radar：自托管的福利聚合服务（116 个源、AI 二审、获取方式分级），或接入已部署实例用 Bot API 拉精选福利/免费额度/限免游戏。"
use_when:
  - "搭一个自己的福利聚合站（116 源 + AI 过滤 + Telegram 推送）"
  - "已有实例，用 RADAR_URL + RADAR_BOT_TOKEN 拉今日精选"
  - "想知道免费/好价信息源有哪些"
not_for:
  - "没有服务器也不打算部署、只想一次性找好价（用 zhao-yang-mao）"
  - "让 AI 自动注册/绑卡/领兑换码"
triggers:
  - "资源雷达"
  - "Resource Radar"
  - "部署福利雷达"
  - "今天有什么免费领"
  - "免费额度"
skill_path: ~/.today/skills/user/resource-radar/SKILL.md
install: |
  git clone https://github.com/AlibabaDamo888/today-resource-radar.git ~/.today/skills/user/resource-radar
commands:
  - "python3 scripts/radar.py items --limit 10 --personal"
  - "python3 scripts/radar.py items --json"
  - "python3 scripts/radar.py prefs"
  - "python3 scripts/radar.py exposures --kind daily --ids 101,102"
  - "python3 scripts/radar.py feedback --item 101 --action star"
input: "已部署实例的 RADAR_URL 与 RADAR_BOT_TOKEN；或一台能跑 Docker 的机器"
output: "精选条目（标题/链接/获取方式/分数/截止/兑换码/理由）；或一份部署方案"
runtime: "客户端只要 Python 3；服务端要 Docker 或 Node 22.5+ / pnpm，另需可选的 LLM key"
upstream: https://github.com/ZiChuanLan/Resource-radar
upstream_stars: "6608"
upstream_license: MIT
license: MIT
modified_from_upstream: true
```

> 用着有问题或想交流，来 https://bbs.todayaiku.cn（Today AI 交流站）

> 上面这段是给 AI 读的固定摘要（字段固定、可直接解析）；下面是人读的说明。

改自 [ZiChuanLan/Resource-radar](https://github.com/ZiChuanLan/Resource-radar)（原名 `freebie-radar`；2026-12-30 11:43 UTC 查询：6608 ★ · 751 fork · MIT · 最近推送 2026-12-29 · TypeScript）。

**先看清**：上游主体是一个自托管 Web 服务，**不是装上就能用的纯脚本技能**。它自带的 agent 技能是 `docs/bot-skill/SKILL.md`（`freebie-radar-bot`，用来接 Bot API）。本仓库转成 Today 技能 `resource-radar`：**接入已部署实例 + 部署指引 + 116 个源清单**。

## 装上能做什么

- 有实例时（`RADAR_URL` + `RADAR_BOT_TOKEN`）：`scripts/radar.py items` 拉精选，`exposures` / `feedback` 回传偏好。
- 没实例时：照 `references/ai-deploy.md` 的那段 prompt 部署（Docker、2C/1G 起、`127.0.0.1:8788`），再回来用。

## 改了什么（相对上游）

- 新增 `SKILL.md`（何时用/不用、两种用法、字段与 `obtain` 分级、Today 适配）；上游 `docs/bot-skill/SKILL.md` → `references/upstream-skill.md`。
- 新增 `scripts/radar.py`：零依赖 Bot API 客户端（items / prefs / exposures / feedback），已用本地 mock 服务测通。
- 选搬上游 `docs/` 中 14 篇用户向文档放进 `references/`（接口契约、部署、AI、源清单等）。

## 没搬什么

- 上游应用本体（`app/`、`tests/`、`Dockerfile`、compose、`src/` 等）与依赖锁文件——要部署直接 clone 上游仓库。
- `docs/` 里偏维护者/UI 细节的文档（`accounts.md`、`perf.md`、`ui-*.md`、`workspace-architecture.md`、`release.md`、`checks.md`、`timing.md`、`cli.md`、`classification-review.md`、`index.md`、`android-assets.md`、中英日 README、CHANGELOG）。

## 实测（2026-12-30，Today Linux 沙箱）

- `scripts/radar.py` ✅ 本地 mock：`items`（带 `personal=1`）、`items --json`、`prefs`、`exposures`、`feedback` 全部 200。
- 真实实例 ⚠️ 没有（本机未部署），未做真实联网测试。
- 上游服务要求 Node 22.5+ / pnpm 或 Docker；沙箱有 node，但部署需对外端口与常驻进程，没在沙箱尝试。

## 安全扫描（skillspector --no-llm，2026-12-30）

- 分数 100 / CRITICAL / DO_NOT_INSTALL，26 条命中——**逐条人工读过，全是静态规则误报**：
  - CRITICAL Data Flow（`scripts/radar.py:52`）：`r.read()` 读的是雷达 API 的响应，再 `json.loads` 打印，不是外传。
  - HIGH analysis-evasion（SKILL.md）：命中的是文件名 `deploy-no-vps.md` 里的字样。
  - HIGH 提权/工具误用（`references/ai-deploy.md`、`deploy.md`）：上游部署文档里的 `docker compose` / `docker compose --profile cf` 命令。
  - MEDIUM 数据外传（多篇 references）：文档在讲 API Key、Token、Cookie 怎么配（如 `ADMIN_TOKEN`、`AI_API_KEY`、`RADAR_BOT_TOKEN`），不是代码在收。
- 人工结论：**可用**。`scripts/radar.py` 只连 `RADAR_URL` 这一个地址、只带 `RADAR_BOT_TOKEN`，无遥测；没有部署动作、不会自己开端口。

## 目录

```
LICENSE
NOTICE.md
README.md
SKILL.md
references/{ai-deploy,ai,bot-integration,classification,data-sources,deploy-no-vps,deploy,features,login-sites,muse-quickstart,obtain,push,security,upstream-skill,webhook-integration}.md
scripts/radar.py
```

## 致谢

- 上游：[ZiChuanLan/Resource-radar](https://github.com/ZiChuanLan/Resource-radar)（MIT，© 2026 ZiChuanLan）

## 许可证

MIT，见 `LICENSE`。
