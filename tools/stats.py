#!/usr/bin/env python3
"""插件库每个插件大约装了多少次：index.json 的 installs，Win顺 的插件库显示它、按它排序。

用法：
  python tools/stats.py --out dist/stats.json                       查 GitHub 接口，写 {id: 次数}
  python tools/stats.py --out dist/stats.json --previous OLD.json   查不到的仓库用 OLD（已发布的 index.json）里的数
  python tools/stats.py                                             只打印

怎么估：插件的每个版本在 Release 上有一个包 <id>-X.Y.Z.wsplugin，GitHub 记着每个包下载了几次。
Win顺 装插件、自动更新插件都下载这个包，装着它的电脑每出一个新版本就再下一次，所以把各版本的次数加起来，
更新得勤的插件会被算上很多遍（截图插件 51 个版本加起来 1.2 万次，真装着的约 1 千台）。这里取下载最多的
那一个版本的次数：大约是同一时候装着它的电脑有多少。随 Win顺 自带的（bundled）不算，它们不从插件库下载。
一个仓库查不到（网络、限流），它的插件用 --previous 里的数；那里也没有，就不写，Win顺 那时不显示安装量。
只用标准库，Python 3.10+；设了 GH_TOKEN 或 GITHUB_TOKEN 就带上（不带每小时只能查 60 次）。
"""
from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I 不会自己加脚本所在的文件夹
import registry  # noqa: E402


def estimate(pid: str, releases: list[dict]) -> int | None:
    """`pid` 各版本的包里下载最多的那个的次数；一个包也没有是 None。草稿不算。"""
    counts = []
    for release in releases:
        if release.get("draft"):
            continue
        for asset in release.get("assets") or []:
            m = registry.ASSET_RE.fullmatch(asset.get("name") or "")
            count = asset.get("download_count")
            if m and m["id"] == pid and isinstance(count, int) and not isinstance(count, bool) and count >= 0:
                counts.append(count)
    return max(counts) if counts else None


def previous_counts(index: dict | None) -> dict[str, int]:
    """已发布的 index.json 里每个插件的 installs。"""
    out: dict[str, int] = {}
    for item in (index or {}).get("plugins") or []:
        pid, count = item.get("id"), item.get("installs")
        if isinstance(pid, str) and isinstance(count, int) and not isinstance(count, bool) and count >= 0:
            out[pid] = count
    return out


def collect(entries: list[dict], releases_of: Callable[[str], list[dict]] = registry.releases,
            previous: dict[str, int] | None = None) -> tuple[dict[str, int], list[str]]:
    """({id: 次数}, 问题)。每个仓库只问一次 GitHub；随 Win顺 自带的不算。"""
    previous = previous or {}
    by_repo: dict[str, list[str]] = {}
    for e in entries:
        if not e.get("bundled") and isinstance(e.get("repo"), str) and isinstance(e.get("id"), str):
            by_repo.setdefault(e["repo"], []).append(e["id"])
    counts: dict[str, int] = {}
    problems: list[str] = []
    for repo, ids in sorted(by_repo.items()):
        try:
            releases = releases_of(repo)
        except registry.FetchError as ex:
            problems.append(f"{repo}：{ex}；{'、'.join(ids)} 用上一次的数")
            counts.update({pid: previous[pid] for pid in ids if pid in previous})
            continue
        for pid in ids:
            count = estimate(pid, releases)
            if count is None:
                count = previous.get(pid)
            if count is not None:
                counts[pid] = count
    return dict(sorted(counts.items())), problems


def load_entries(root: Path) -> list[dict]:
    return [registry.load_json(path) for path in sorted((root / "plugins").glob("*.json"))]


LIVE_INDEX = f"https://github.com/{registry.REPO}/releases/download/index/index.json"


def live_counts(root: Path, fetch: Callable[[str], bytes] = registry.fetch,
                releases_of: Callable[[str], list[dict]] = registry.releases) -> tuple[dict[str, int], list[str]]:
    """像 --previous 那样估，“上一次的数”取自网上已发布的 index.json（index.py 在 GitHub Actions 里用它）。"""
    previous: dict[str, int] = {}
    problems: list[str] = []
    try:
        data = json.loads(fetch(LIVE_INDEX).decode("utf-8-sig"))
        previous = previous_counts(data if isinstance(data, dict) else None)
    except (registry.FetchError, ValueError) as ex:
        problems.append(f"没取到已发布的 index.json（{ex}），查不到的仓库这次没有安装量")
    counts, more = collect(load_entries(root), releases_of, previous)
    return counts, problems + more


def main() -> int:
    ap = argparse.ArgumentParser(description="按 GitHub Release 上包的下载次数估算每个插件装了多少次")
    ap.add_argument("--out", metavar="FILE", help="写到这个文件（{id: 次数}）；不给就只打印")
    ap.add_argument("--previous", metavar="OLD", help="已发布的 index.json：查不到的仓库用它里面的数")
    ap.add_argument("--root", default=str(registry.ROOT), help="插件库仓库，默认是工具所在的这个")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    args = ap.parse_args()

    previous: dict[str, int] = {}
    if args.previous:
        try:
            previous = previous_counts(json.loads(Path(args.previous).read_text(encoding="utf-8-sig")))
        except (OSError, ValueError) as ex:
            print(f"警告：没读到 {args.previous}（{ex}）")
    counts, problems = collect(load_entries(Path(args.root).resolve()), previous=previous)
    for text in problems:
        print("警告：" + text)
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(registry.dumps(counts).encode("utf-8"))
        print(f"写了 {out}（{len(counts)} 个插件）")
    else:
        for pid, count in sorted(counts.items(), key=lambda kv: -kv[1]):
            print(f"{count:7d}  {pid}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
