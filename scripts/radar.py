#!/usr/bin/env python3
"""资源雷达（Resource Radar）Bot API 极简只读客户端 —— Today 改造版新增。

零第三方依赖，只用 Python 标准库。需要两个环境变量：
  RADAR_URL       例如 https://radar.example.com   （或 http://127.0.0.1:8788）
  RADAR_BOT_TOKEN 站点「我的 → 个人 Bot 接入」自助生成（frbot_xxx）

子命令：
  items     拉条目（默认 limit=5，sort=score，personal=1）
  prefs     查偏好画像
  exposures 回传曝光（POST，需要 --ids）
  feedback  同步反馈（POST，需要 --item 与 --action）

只做读取与「回传曝光/反馈」两类写入；不会改雷达的任何配置，不碰登录 Cookie。
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request


def _env(name):
    v = os.environ.get(name, "").strip()
    if not v:
        sys.stderr.write(f"缺环境变量 {name}（见 references/muse-quickstart.md）\n")
        sys.exit(2)
    return v


def _base():
    u = _env("RADAR_URL").rstrip("/")
    if not (u.startswith("http://") or u.startswith("https://")):
        sys.stderr.write("RADAR_URL 必须以 http:// 或 https:// 开头\n")
        sys.exit(2)
    return u


def _call(method, path, params=None, body=None, timeout=30):
    url = _base() + path
    if params:
        url += "?" + urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Bearer " + _env("RADAR_BOT_TOKEN"))
    req.add_header("Accept", "application/json")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        sys.stderr.write(f"HTTP {e.code}: {raw[:300]}\n")
        sys.exit(1)
    except urllib.error.URLError as e:
        sys.stderr.write(f"连不上雷达：{e.reason}\n")
        sys.exit(1)
    try:
        return json.loads(raw)
    except ValueError:
        sys.stderr.write("返回不是 JSON：" + raw[:200] + "\n")
        sys.exit(1)


def cmd_items(a):
    params = {
        "limit": a.limit,
        "sort": a.sort,
        "since": a.since,
        "after": a.after,
        "offset": a.offset,
    }
    if a.personal:
        params["personal"] = "1"
    d = _call("GET", "/api/bot/items", params=params)
    if a.json:
        print(json.dumps(d, ensure_ascii=False, indent=2))
        return
    items = d.get("items", [])
    print(f"# {len(items)} 条 · has_more={d.get('has_more')} · next_cursor={d.get('next_cursor')}")
    for it in items:
        exp = it.get("expires_at")
        tail = f" · 截止 {exp[:10]}" if exp else ""
        codes = it.get("codes") or []
        print(f"- [{it.get('obtain') or '?'}·{it.get('category') or '?'}·{it.get('score')}] {it.get('title')}")
        print(f"  {it.get('url')}  ({it.get('source')}){tail}")
        if codes:
            print("  码: " + ", ".join(codes))
        if it.get("ai_reason"):
            print(f"  理由: {it.get('ai_reason')}")


def cmd_prefs(a):
    print(json.dumps(_call("GET", "/api/bot/preferences"), ensure_ascii=False, indent=2))


def cmd_exposures(a):
    ids = [int(x) for x in a.ids.replace(" ", "").split(",") if x]
    if not ids:
        sys.stderr.write("--ids 例：--ids 101,102,103\n")
        sys.exit(2)
    body = {"kind": a.kind, "itemIds": ids}
    print(json.dumps(_call("POST", "/api/bot/exposures", body=body), ensure_ascii=False))


def cmd_feedback(a):
    body = {"itemId": a.item, "action": a.action}
    print(json.dumps(_call("POST", "/api/bot/feedback", body=body), ensure_ascii=False))


def main():
    p = argparse.ArgumentParser(description="资源雷达 Bot API 只读客户端（Today 改造版）")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("items", help="拉条目")
    s.add_argument("--limit", type=int, default=5)
    s.add_argument("--sort", choices=["score", "id"], default="score")
    s.add_argument("--since", help="ISO 时间，增量拉取")
    s.add_argument("--after", type=int, help="仅 sort=id：只返回 id < after 的历史条目")
    s.add_argument("--offset", type=int, help="仅 sort=score：候选池偏移 0–500")
    s.add_argument("--personal", action="store_true", help="附个性化分")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_items)

    s = sub.add_parser("prefs", help="查偏好画像")
    s.set_defaults(fn=cmd_prefs)

    s = sub.add_parser("exposures", help="回传已推送条目的曝光")
    s.add_argument("--kind", default="daily")
    s.add_argument("--ids", required=True)
    s.set_defaults(fn=cmd_exposures)

    s = sub.add_parser("feedback", help="回传点赞/收藏/不想看")
    s.add_argument("--item", type=int, required=True)
    s.add_argument("--action", required=True,
                   choices=["star", "unstar", "like", "unlike", "open", "hide", "restore"])
    s.set_defaults(fn=cmd_feedback)

    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
