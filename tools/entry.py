#!/usr/bin/env python3
"""生成或刷新插件库的一个条目 plugins/<id>.json。

用法：
  python tools/entry.py <包的网址>              下载、检查，写 plugins/<id>.json（已有就刷新）
  python tools/entry.py <包的网址> --print      只打印条目，不写文件（作者仓库的发布工作流用）

包的网址是 GitHub Release 上的附件：https://github.com/作者/仓库/releases/download/标签/<id>-<X.Y.Z>.wsplugin。
工具会下载它（最多 64 MB），在内存里检查压缩包（不许 ..、绝对路径、符号链接），解到系统的临时文件夹，
跑一遍 check.py 的检查，确认 plugin.json 的 id、version 和文件名上的一样，再算 sha256 和大小。
不运行插件里的任何东西。

已有的条目：id、repo、autoUpdate、bundled、hosted、dateAdded 照旧，别的都照包重新生成。
条目里的 notes（Win顺 插件库里的“更新内容”）是 Release 的说明拆成的中文、英文各一份：不用手写，
想要两种语言，就在 Release 说明里先写中文一段，空一行，再写英文一段。只刷新 notes 用 tools/notes.py。
设了 GH_TOKEN 就用它调 GitHub 接口。只用标准库，Python 3.10+。
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I 不会自己加脚本所在的文件夹
import check  # noqa: E402
import registry  # noqa: E402


def make_entry(asset: check.Asset, old: dict | None, args: argparse.Namespace) -> dict:
    """作者和维护者的字段：命令行给了就用，不然照旧条目，再不然用默认；其余的是包里生成的。"""
    old = old or {}

    def kept(key: str, given, default):
        return given if given is not None else old.get(key, default)

    native = getattr(args, "unreviewed_native", False) or old.get("review") == "unreviewed-native" or asset.unreviewed_native
    review = {"review": "unreviewed-native"} if native else {}
    categories = getattr(args, "category", None) or old.get("categories")
    pricing_args = any(getattr(args, attr, None) is not None for attr in ("pricing_model", "billing", "price", "trial", "purchase_url", "sponsor"))
    if pricing_args:
        pricing = dict(old.get("pricing") or {}) if isinstance(old.get("pricing"), dict) else {}
        if getattr(args, "pricing_model", None) is not None:
            pricing["model"] = args.pricing_model
        elif "model" not in pricing:
            pricing["model"] = "freemium" if getattr(args, "purchase_url", None) else "free"
        for attr, key in (("billing", "billing"), ("price", "price"), ("trial", "trial"), ("purchase_url", "url"), ("sponsor", "sponsor")):
            val = getattr(args, attr, None)
            if val is not None:
                if val:
                    pricing[key] = val
                else:
                    pricing.pop(key, None)
        if pricing.get("model") == "free":
            for k in ("billing", "price", "trial", "url"):
                pricing.pop(k, None)
            if "sponsor" not in pricing:
                pricing = None
    else:
        pricing = old.get("pricing")
    closed_source = kept("closedSource", getattr(args, "closed_source", None), False)
    return registry.ordered({
        "id": asset.parts.id,
        "repo": old.get("repo") or asset.parts.repo,
        "autoUpdate": kept("autoUpdate", args.auto_update, True),
        **({"categories": list(dict.fromkeys(categories))} if categories else {}),
        **({"pricing": pricing} if pricing else {}),
        **({"closedSource": True} if closed_source else {}),
        "bundled": kept("bundled", args.bundled, False),
        "hosted": kept("hosted", args.hosted, False),
        **asset.fields,
        **({"notes": asset.notes} if asset.notes else {}),  # Release 的说明；没写就没有这个字段
        **review,
        "dateAdded": args.date_added or old.get("dateAdded") or registry.now(),
    })


def main() -> int:
    ap = argparse.ArgumentParser(description="生成或刷新插件库的一个条目 plugins/<id>.json")
    ap.add_argument("url", help="Release 上的包：https://github.com/作者/仓库/releases/download/标签/<id>-1.2.3.wsplugin")
    ap.add_argument("--print", action="store_true", help="只打印条目，不写文件")
    ap.add_argument("--unreviewed-native", action="store_true", help="收录为未审核原生插件，允许 exe/dll（包里有 exe/dll 时自动加上）；不能自行标记已审核")
    ap.add_argument("--auto-update", action=argparse.BooleanOptionalAction, default=None,
                    help="以后发的新版本自动跟上（新条目默认开；不想要就 --no-auto-update）")
    ap.add_argument("--category", action="append", choices=registry.CATEGORIES, metavar="分类",
                    help=f"Win顺 插件库里按它筛选，可写两次（最多 {registry.MAX_CATEGORIES} 个）：" + "、".join(registry.CATEGORIES)
                    + "。不写就照旧条目")
    ap.add_argument("--pricing-model", choices=registry.PRICING_MODELS, help="收费模式：free（仅赞赏）、freemium（免费版+付费解锁）或 paid（需购买授权）")
    ap.add_argument("--billing", choices=registry.PRICING_BILLINGS, help="计费方式：one-time（永久买断）、yearly（按年付费）或 both（买断或按年）")
    ap.add_argument("--price", metavar="价格", help="简短参考价展示文本（如 ¥19，最多 40 字）")
    ap.add_argument("--trial", metavar="说明", help="免费范围或试用说明（最多 160 字）")
    ap.add_argument("--purchase-url", metavar="HTTPS网址", help="外部正规购买/授权页面（freemium/paid 必填）")
    ap.add_argument("--sponsor", metavar="HTTPS网址", help="可选：自愿赞赏作者的外部 https:// 页面")
    ap.add_argument("--closed-source", action=argparse.BooleanOptionalAction, default=None,
                    help="未审核原生付费插件源码未公开时标注 true")
    ap.add_argument("--root", default=str(registry.ROOT), help="插件库仓库，默认是工具所在的这个")
    maintainer = ap.add_argument_group("只有维护者用")
    maintainer.add_argument("--bundled", action=argparse.BooleanOptionalAction, default=None, help="随 Win顺 自带")
    maintainer.add_argument("--hosted", action=argparse.BooleanOptionalAction, default=None,
                            help="在本仓库的 legacy/ 里打包发布")
    maintainer.add_argument("--date-added", metavar="TIME", help="第一次收录的时间，如 2026-10-23T09:12:34Z（迁移老条目用）")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    args = ap.parse_args()

    parts = registry.asset_url(args.url)
    if parts is None:
        print("错误：网址要像 https://github.com/作者/仓库/releases/download/标签/<id>-1.2.3.wsplugin", file=sys.stderr)
        return 1
    if args.date_added and registry.parse_time(args.date_added) is None:
        print("错误：--date-added 要像 2026-10-23T09:12:34Z 这样（UTC）", file=sys.stderr)
        return 1
    root = Path(args.root).resolve()
    path = registry.entry_path(root, parts.id)
    old = None
    if path.is_file():
        try:
            old = registry.load_json(path)
        except (ValueError, UnicodeDecodeError) as ex:
            print(f"错误：{path} 读不出来：{ex}", file=sys.stderr)
            return 1
        old = old if isinstance(old, dict) else None
    if old and isinstance(old.get("repo"), str) and old["repo"].lower() != parts.repo.lower():
        print(f"错误：plugins/{parts.id}.json 的 repo 是 {old['repo']}，这个包却在 {parts.repo}。"
              "换仓库要先和维护者说好（开个 Issue）", file=sys.stderr)
        return 1

    asset = check.check_asset(args.url, expected_id=parts.id,
                              unreviewed_native=args.unreviewed_native or bool(old and old.get("review") == "unreviewed-native"),
                              auto_native=True)
    if asset.unreviewed_native and not args.unreviewed_native and not (old and old.get("review") == "unreviewed-native"):
        print("包里有 exe/dll：按未审核的原生插件收录（条目带 review: unreviewed-native）", file=sys.stderr)
    for text in asset.warnings:
        print("警告：" + text, file=sys.stderr)
    for text in asset.errors:
        print("错误：" + text, file=sys.stderr)
    if asset.errors:
        print("检查没过，没有写条目", file=sys.stderr)
        return 1
    entry = make_entry(asset, old, args)
    report = check.Report(parts.id)
    check.check_entry_fields(report, entry, root)
    for text in report.errors:
        print("错误：" + text, file=sys.stderr)
    if report.errors:
        return 1

    if args.print:
        sys.stdout.write(registry.dumps(entry))
        return 0
    changed = old is None or registry.dumps(old) != registry.dumps(entry)
    registry.write_json(path, entry)
    print(f"{'写了' if changed else '没有变化：'} plugins/{parts.id}.json（{parts.id} {entry['version']}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
