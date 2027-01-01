#!/usr/bin/env python3
"""Tests for optional plugin pricing, sponsor links and closedSource entries."""
from __future__ import annotations

import argparse
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))

import check  # noqa: E402
import entry as entry_tool  # noqa: E402
import index as index_tool  # noqa: E402
import registry  # noqa: E402


def base_entry(pid: str = "dev.tool", *, review: str | None = None, min_winshun: str = "0.99.41") -> dict:
    e = {
        "id": pid,
        "repo": "dev/winshun-tool",
        "autoUpdate": True,
        "categories": ["productivity"],
        "version": "1.0.0",
        "url": f"https://github.com/dev/winshun-tool/releases/download/v1.0.0/{pid}-1.0.0.wsplugin",
        "sha256": "a" * 64,
        "size": 1024,
        "name": {"zh": "工具", "en": "Tool"},
        "description": {"zh": "示例插件", "en": "Sample plugin"},
        "author": "dev",
        "license": "MIT",
        "homepage": "https://github.com/dev/winshun-tool",
        "keywords": ["tool"],
        "permissions": [],
        "runtime": {"mode": "resident", "program": "tool.exe" if review else "python"},
        "minWinShun": min_winshun,
        "releaseDate": "2027-01-01T00:00:00Z",
        "dateAdded": "2027-01-01T00:00:00Z",
    }
    if review:
        e["review"] = review
    return e


def validate(obj: dict) -> list[str]:
    r = check.Report(obj["id"])
    with tempfile.TemporaryDirectory() as tmp:
        check.check_entry_fields(r, obj, Path(tmp))
    return r.errors


class PricingEntryTests(unittest.TestCase):
    def test_free_with_sponsor_valid_without_bumping_min_winshun(self) -> None:
        obj = base_entry(min_winshun="0.18.0")
        obj["pricing"] = {"model": "free", "sponsor": "https://afdian.com/a/dev"}
        self.assertEqual(validate(obj), [])

    def test_free_rejects_paid_fields_or_empty_pricing(self) -> None:
        obj = base_entry(min_winshun="0.18.0")
        obj["pricing"] = {"model": "free"}
        self.assertTrue(validate(obj))

        obj["pricing"] = {"model": "free", "sponsor": "https://afdian.com/a/dev", "price": "¥19"}
        self.assertTrue(validate(obj))

    def test_freemium_and_paid_valid_and_index_passthrough(self) -> None:
        obj = base_entry(review="unreviewed-native", min_winshun="0.99.41")
        obj["closedSource"] = True
        obj["pricing"] = {
            "model": "paid",
            "billing": "both",
            "price": {"zh": "¥29 / ¥12年", "en": "$4.99"},
            "trial": {"zh": "7 天全功能免费试用", "en": "7-day free trial"},
            "url": "https://store.example.com/tool",
            "sponsor": "https://github.com/sponsors/dev",
        }
        self.assertEqual(validate(obj), [])

        item = index_tool.item_of(obj)
        self.assertEqual(item["pricing"], obj["pricing"])
        self.assertTrue(item["closedSource"])
        table = index_tool.table([item])
        self.assertIn("付费 · ¥29 / ¥12年", table)
        self.assertIn("闭源", table)

    def test_paid_requires_https_url_and_min_winshun(self) -> None:
        # Missing url
        obj = base_entry(min_winshun="0.99.41")
        obj["pricing"] = {"model": "freemium", "billing": "one-time", "price": "¥19"}
        self.assertTrue(validate(obj))

        # Non-https or userinfo url rejected
        for bad_url in (
            "http://afdian.com/item/1",
            "file:///C:/calc.exe",
            "https://user:pass@afdian.com/item/1",
            "https://afdian.com/item/1\n",
        ):
            obj["pricing"]["url"] = bad_url
            self.assertTrue(validate(obj), f"should reject {bad_url!r}")

        # Valid url, but minWinShun too old
        obj["pricing"]["url"] = "https://afdian.com/item/1"
        obj["minWinShun"] = "0.99.40"
        self.assertTrue(validate(obj))

    def test_official_or_bundled_cannot_be_paid(self) -> None:
        obj = base_entry("winshun.demo", min_winshun="0.99.41")
        obj["pricing"] = {"model": "paid", "url": "https://example.com/buy"}
        self.assertTrue(validate(obj))

        obj2 = base_entry("dev.demo", min_winshun="0.99.41")
        obj2["bundled"] = True
        obj2["pricing"] = {"model": "freemium", "url": "https://example.com/buy"}
        self.assertTrue(validate(obj2))

    def test_closed_source_only_for_unreviewed_native_paid(self) -> None:
        # Script plugin cannot set closedSource
        obj = base_entry(min_winshun="0.99.41")
        obj["closedSource"] = True
        obj["pricing"] = {"model": "paid", "url": "https://example.com/buy"}
        self.assertTrue(validate(obj))

        # Free unreviewed native cannot set closedSource
        obj2 = base_entry(review="unreviewed-native", min_winshun="0.99.41")
        obj2["closedSource"] = True
        self.assertTrue(validate(obj2))

    def test_price_and_trial_reject_newlines_and_excess_length(self) -> None:
        obj = base_entry(min_winshun="0.99.41")
        obj["pricing"] = {"model": "paid", "url": "https://example.com/buy", "price": "¥19\n买断"}
        self.assertTrue(validate(obj))

        obj["pricing"]["price"] = "9" * (registry.PRICE_MAX + 1)
        self.assertTrue(validate(obj))

        obj["pricing"]["price"] = "¥19"
        obj["pricing"]["trial"] = "试" * (registry.TRIAL_MAX + 1)
        self.assertTrue(validate(obj))

    def test_entry_tool_preserves_and_updates_pricing(self) -> None:
        asset = check.Asset("https://github.com/dev/winshun-tool/releases/download/v1.1.0/dev.tool-1.1.0.wsplugin")
        asset.unreviewed_native = True
        asset.fields = {
            "version": "1.1.0",
            "url": asset.url,
            "sha256": "b" * 64,
            "size": 2048,
            "name": "Tool",
            "description": "Sample",
            "author": "dev",
            "license": "Commercial",
            "homepage": "https://github.com/dev/winshun-tool",
            "keywords": ["tool"],
            "permissions": [],
            "runtime": {"mode": "resident", "program": "tool.exe"},
            "minWinShun": "0.99.41",
            "releaseDate": "2027-01-02T00:00:00Z",
        }
        old = base_entry(review="unreviewed-native", min_winshun="0.99.41")
        old["closedSource"] = True
        old["pricing"] = {"model": "paid", "billing": "one-time", "price": "¥19", "url": "https://store.example.com/tool"}
        blank_args = argparse.Namespace(
            unreviewed_native=False, auto_update=None, category=None, bundled=None, hosted=None, date_added=None,
            pricing_model=None, billing=None, price=None, trial=None, purchase_url=None, sponsor=None, closed_source=None,
        )
        kept = entry_tool.make_entry(asset, old, blank_args)
        self.assertEqual(kept["pricing"], old["pricing"])
        self.assertTrue(kept["closedSource"])
        self.assertEqual(validate(kept), [])

        # Override price via CLI
        updated_args = argparse.Namespace(**vars(blank_args))
        updated_args.price = "¥29"
        updated_args.billing = "both"
        updated = entry_tool.make_entry(asset, old, updated_args)
        self.assertEqual(updated["pricing"]["price"], "¥29")
        self.assertEqual(updated["pricing"]["billing"], "both")
        self.assertEqual(validate(updated), [])

    def test_existing_free_items_unchanged_in_index(self) -> None:
        obj = base_entry(min_winshun="0.18.0")
        item = index_tool.item_of(obj)
        self.assertNotIn("pricing", item)
        self.assertNotIn("closedSource", item)


if __name__ == "__main__":
    unittest.main()
