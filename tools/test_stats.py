"""插件库的分类（条目的 categories）和安装量（index.json 的 installs，tools/stats.py 估的）。

不联网：GitHub 接口换成假的。
"""
import argparse
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check
import entry as entry_tool
import index
import registry
import stats
import test_community_native as fixtures
import update


def asset(name, count):
    return {"name": name, "download_count": count}


def release(*assets, draft=False):
    return {"draft": draft, "assets": list(assets)}


class Estimate(unittest.TestCase):
    def test_the_most_downloaded_version_not_the_sum(self):
        # Each update is downloaded again by every computer that has the plugin: the versions are not added up.
        releases = [release(asset("a.b-1.0.2.wsplugin", 40)), release(asset("a.b-1.0.1.wsplugin", 95)),
                    release(asset("a.b-1.0.0.wsplugin", 60))]
        self.assertEqual(stats.estimate("a.b", releases), 95)

    def test_only_the_plugins_own_packages(self):
        releases = [release(asset("a.b-1.0.0.wsplugin", 7), asset("a.bc-1.0.0.wsplugin", 900),
                            asset("a.b-1.0.0.zip", 500), asset("a.b-latest.wsplugin", 300), asset("a.b-1.0.0.wsplugin.sha256", 80))]
        self.assertEqual(stats.estimate("a.b", releases), 7)

    def test_drafts_and_odd_counts_are_left_out(self):
        releases = [release(asset("a.b-2.0.0.wsplugin", 999), draft=True),
                    release(asset("a.b-1.0.0.wsplugin", True), asset("a.b-1.1.0.wsplugin", -1), asset("a.b-1.2.0.wsplugin", "5"))]
        self.assertIsNone(stats.estimate("a.b", releases))
        self.assertIsNone(stats.estimate("a.b", []))
        self.assertEqual(stats.estimate("a.b", [release(asset("a.b-1.0.0.wsplugin", 0))]), 0)


class Collect(unittest.TestCase):
    ENTRIES = [{"id": "a.one", "repo": "A/one"}, {"id": "a.two", "repo": "A/shared"}, {"id": "a.three", "repo": "A/shared"},
               {"id": "w.bundled", "repo": "A/shared", "bundled": True}]
    RELEASES = {"A/one": [release(asset("a.one-1.0.0.wsplugin", 12))],
                "A/shared": [release(asset("a.two-1.0.0.wsplugin", 3), asset("w.bundled-1.0.0.wsplugin", 50))]}

    def test_each_repository_asked_once_and_bundled_ones_skipped(self):
        asked = []

        def releases_of(repo):
            asked.append(repo)
            return self.RELEASES[repo]

        counts, problems = stats.collect(self.ENTRIES, releases_of)
        self.assertEqual(sorted(asked), ["A/one", "A/shared"])
        self.assertEqual(counts, {"a.one": 12, "a.two": 3})  # a.three has no package; the bundled one comes with Win顺
        self.assertEqual(problems, [])

    def test_a_repository_that_cannot_be_asked_keeps_the_previous_numbers(self):
        def releases_of(repo):
            if repo == "A/shared":
                raise registry.FetchError("HTTP 502")
            return self.RELEASES[repo]

        counts, problems = stats.collect(self.ENTRIES, releases_of, previous={"a.two": 30, "a.one": 1, "w.bundled": 9})
        self.assertEqual(counts, {"a.one": 12, "a.two": 30})
        self.assertEqual(len(problems), 1)
        self.assertIn("A/shared", problems[0])

    def test_previous_numbers_read_from_a_published_index(self):
        published = {"plugins": [{"id": "a.one", "installs": 5}, {"id": "a.two"}, {"id": "a.three", "installs": "7"},
                                 {"id": "a.four", "installs": True}, {"installs": 3}]}
        self.assertEqual(stats.previous_counts(published), {"a.one": 5})
        self.assertEqual(stats.previous_counts(None), {})


class IndexFields(unittest.TestCase):
    def test_installs_and_categories_are_added_only_when_there_are_some(self):
        e = fixtures.entry()
        item = index.item_of(e)
        self.assertNotIn("installs", item)
        self.assertNotIn("categories", item)
        item = index.item_of(dict(e, categories=["system", "developer"]), installs=42)
        self.assertEqual(item["categories"], ["system", "developer"])
        self.assertEqual(item["installs"], 42)
        self.assertEqual(list(item)[:16], list(index.item_of(e))[:16])  # the fields old Win顺 versions read, unmoved

    def test_stats_file_keeps_only_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "stats.json"
            path.write_text(json.dumps({"a.one": 4, "a.two": -1, "a.three": "5", "a.four": True, "a.five": 0}), encoding="utf-8")
            self.assertEqual(index.read_stats(path), {"a.one": 4, "a.five": 0})
            path.write_text("[]", encoding="utf-8")
            with self.assertRaises(ValueError):
                index.read_stats(path)

    def test_compare_ignores_the_changing_counts(self):
        e = fixtures.entry()
        old = {"schema": 1, "plugins": [index.item_of(e, installs=10)]}
        new = {"schema": 1, "plugins": [index.item_of(e, installs=12)]}
        problems, _ = index.compare(old, new)
        self.assertEqual(problems, [])


class LiveCounts(unittest.TestCase):
    """index.py in GitHub Actions estimates by itself, the published index.json giving the previous counts."""

    entries = [{"id": "a.one", "repo": "x/one"}, {"id": "a.two", "repo": "x/two"},
               {"id": "a.three", "repo": "x/one", "bundled": True}]

    def test_a_repository_not_answering_keeps_the_published_count(self):
        live = json.dumps({"plugins": [{"id": "a.two", "installs": 17}, {"id": "a.one", "installs": 2}]}).encode()

        def releases_of(repo):
            if repo == "x/two":
                raise registry.FetchError("HTTP 403")
            return [release(asset("a.one-1.0.0.wsplugin", 5))]

        with patch.object(stats, "load_entries", return_value=self.entries):
            counts, problems = stats.live_counts(Path("."), fetch=lambda url: live, releases_of=releases_of)
        self.assertEqual(counts, {"a.one": 5, "a.two": 17})
        self.assertEqual(len(problems), 1)

    def test_no_published_index(self):
        def fetch(url):
            raise registry.FetchError("HTTP 404")

        with patch.object(stats, "load_entries", return_value=self.entries):
            counts, problems = stats.live_counts(Path("."), fetch=fetch,
                                                 releases_of=lambda repo: [release(asset("a.one-1.0.0.wsplugin", 5))])
        self.assertEqual(counts, {"a.one": 5})
        self.assertIn("index.json", problems[0])

    def test_index_estimates_only_in_actions_and_only_without_stats(self):
        seen = []

        def build(root, readme_dir=None, installs=None):
            seen.append(installs)
            return None  # main stops there

        with tempfile.TemporaryDirectory() as tmp, patch.object(index, "build_index", build), \
                patch.object(stats, "live_counts", return_value=({"a.one": 3}, [])):
            stats_file = Path(tmp) / "stats.json"
            stats_file.write_text(json.dumps({"a.one": 9}), encoding="utf-8")
            for actions, argv in ((True, []), (False, []), (True, ["--stats", str(stats_file)])):
                with patch.dict(os.environ, {"GITHUB_ACTIONS": "true"} if actions else {}), \
                        patch.object(sys, "argv", ["index.py", "--out", tmp] + argv):
                    if not actions:
                        os.environ.pop("GITHUB_ACTIONS", None)
                    self.assertEqual(index.main(), 1)
        self.assertEqual(seen, [{"a.one": 3}, None, {"a.one": 9}])


class Categories(unittest.TestCase):
    def check(self, **change):
        with tempfile.TemporaryDirectory() as tmp:
            e = dict(fixtures.entry(), **change)
            report = check.Report(e["id"])
            check.check_entry_fields(report, e, Path(tmp))
            return report

    def test_known_categories_one_or_two(self):
        self.assertEqual(self.check(categories=["images"]).errors, [])
        self.assertEqual(self.check(categories=["system", "developer"]).errors, [])
        for bad in ([], ["games"], ["images", "images"], ["images", "ai", "search"], "images", [1], {"images": True}):
            with self.subTest(categories=bad):
                self.assertTrue(self.check(categories=bad).errors)

    def test_no_categories_is_only_a_warning(self):
        report = self.check()
        self.assertEqual(report.errors, [])
        self.assertTrue(any("categories" in w for w in report.warnings))

    def test_every_listed_plugin_has_categories(self):
        for path in sorted((registry.ROOT / "plugins").glob("*.json")):
            with self.subTest(entry=path.name):
                categories = registry.load_json(path).get("categories")
                self.assertIsInstance(categories, list)
                self.assertTrue(set(categories) <= set(registry.CATEGORIES))

    def test_entry_tool_keeps_or_sets_them(self):
        e = dict(fixtures.entry(), categories=["files"])
        with patch.object(registry, "fetch", return_value=fixtures.package()):
            asset = check.check_asset(e["url"], unreviewed_native=True)
        args = argparse.Namespace(auto_update=None, bundled=None, hosted=None, unreviewed_native=True, date_added=None, category=None)
        kept = entry_tool.make_entry(asset, e, args)
        self.assertEqual(kept["categories"], ["files"])
        self.assertEqual(list(kept)[:5], ["id", "repo", "autoUpdate", "review", "categories"])
        args.category = ["system", "developer", "system"]
        self.assertEqual(entry_tool.make_entry(asset, e, args)["categories"], ["system", "developer"])
        self.assertNotIn("categories", entry_tool.make_entry(asset, None, argparse.Namespace(
            auto_update=None, bundled=None, hosted=None, unreviewed_native=True, date_added=None)))

    def test_automatic_updates_keep_them(self):
        old = dict(fixtures.entry(), categories=["windows"])
        info = {"browser_download_url": old["url"]}
        published = {"draft": False, "prerelease": False, "published_at": "2026-11-06T00:00:00Z", "body": None,
                     "assets": [{"name": "community.native-1.0.0.wsplugin"}]}
        with patch.object(registry, "fetch", return_value=fixtures.package()), \
                patch.object(registry, "release_by_tag", return_value=published):
            _, _, new = update.look(old, "1.0.0", published, info)
        self.assertEqual(new["categories"], ["windows"])


if __name__ == "__main__":
    unittest.main()
