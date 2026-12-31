# NOTICE

本仓库是 **Today 改造版**，上游为 [ZiChuanLan/Resource-radar](https://github.com/ZiChuanLan/Resource-radar)（原名 `freebie-radar`；MIT，6608 ★ / 751 fork，2026-12-30 11:43 UTC 查询；© 2026 ZiChuanLan）。

## 改了什么

- 新增 Today 版 `SKILL.md`（何时用/不用、两种用法、Bot API 字段、`obtain` 分级、Today 适配）；上游 `docs/bot-skill/SKILL.md`（`freebie-radar-bot`）移到 `references/upstream-skill.md`。
- 新增 `scripts/radar.py`：零依赖 Bot API 客户端（标准库 urllib），本仓库原创，MIT。
- 新增 `README.md`、`NOTICE.md`。
- 从上游 `docs/` 选搬 14 篇文档到 `references/`（原样，未改内容）：ai-deploy、ai、bot-integration、classification、data-sources、deploy-no-vps、deploy、features、login-sites、muse-quickstart、obtain、push、security、webhook-integration。

## 没搬什么

- 上游应用源码与运行所需文件（`app/`、`src/`、`tests/`、`package.json`、`Dockerfile`、`docker-compose.yml`、`fly.toml`、`railway.toml`、`.env.example` 等）——部署请直接 clone 上游仓库。
- 面向维护者/UI 细节的文档：accounts、perf、ui-*、workspace-architecture、release、checks、timing、cli、classification-review、index、android-assets、README*.md、CHANGELOG.md、DESIGN.md、PRODUCT.md 等。
- 上游页面内指向其 VitePress 站点的相对链接未改写。

## 版权

- 上游：© 2026 ZiChuanLan，MIT，见 `LICENSE`。
- Today 改造部分（`SKILL.md`、`README.md`、`NOTICE.md`、`scripts/radar.py`）：MIT。
