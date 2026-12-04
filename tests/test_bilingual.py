# SPDX-License-Identifier: MIT
"""Check language navigation and shared teaching-model inputs without a browser."""
from __future__ import annotations

import json
import posixpath
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build_portal as portal
from public_scope import ScopeError, load_public_paths


def embedded(page: str, identifier: str) -> dict:
    match = re.search(r'<script id="' + identifier + r'" type="application/json">(.*?)</script>', page, re.S)
    return json.loads(match.group(1))


class BilingualTests(unittest.TestCase):
    def test_all_generated_pages_are_current(self):
        for path, expected in portal.generated_pages().items():
            with self.subTest(path=path):
                self.assertEqual((ROOT / path).read_text(encoding="utf-8"), expected)
                self.assertNotRegex(expected, r"__[A-Z][A-Z0-9_]*__")

    def test_portal_language_documents_and_reciprocal_navigation(self):
        zh = embedded(portal.build_html(language="zh"), "portal-data")
        en = embedded(portal.build_html(language="en"), "portal-data")
        self.assertEqual(len(zh["documents"]), len(en["documents"]))
        for language, current, other in [("zh", zh, en), ("en", en, zh)]:
            for path, counterpart in current["counterparts"].items():
                self.assertIn(counterpart, other["documents"])
                self.assertEqual(other["counterparts"][counterpart], path)
                if path.endswith(".md") and path != ".github/PULL_REQUEST_TEMPLATE.md":
                    self.assertEqual(path.endswith(".en.md"), language == "en")
                    self.assertIn('data-doc="' + counterpart + '"', current["documents"][path]["html"])

    def test_english_resources_use_same_public_targets(self):
        paths = load_public_paths()
        zh = embedded(portal.build_html(), "portal-data")["resources"]
        en = embedded(portal.build_html(language="en"), "portal-data")["resources"]
        self.assertEqual(len(zh), len(en))
        for original, translated in zip(zh, en):
            self.assertEqual(original["category"], translated["category"])
            self.assertEqual([portal.localized_path(link["path"], "en", paths) for link in original["links"]],
                             [link["path"] for link in translated["links"]])

    def test_document_pairs_and_english_internal_links(self):
        paths = set(load_public_paths())
        for path in sorted(p for p in paths if p.endswith(".en.md")):
            zh = path.replace(".en.md", ".md")
            self.assertIn(zh, paths)
            text = (ROOT / path).read_text(encoding="utf-8")
            self.assertIn("[中文](" + Path(zh).name + ")", text.splitlines()[2])
            self.assertIn("[English](" + Path(path).name + ")", (ROOT / zh).read_text(encoding="utf-8").splitlines()[2])
            # Only explicit Chinese navigation should lead to a Chinese counterpart.
            for label, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", text):
                parts = urlsplit(target)
                if parts.scheme or parts.netloc or "中文" in label:
                    continue
                resolved = posixpath.normpath(posixpath.join(posixpath.dirname(path), parts.path))
                self.assertFalse(resolved.endswith(".md") and not resolved.endswith(".en.md") and resolved[:-3] + ".en.md" in paths,
                                 path + ": " + target)

    def test_translation_tokens_and_message_arguments_match(self):
        zh, en = portal.language_data(ROOT, "zh"), portal.language_data(ROOT, "en")
        for section in ["portal_text", "demo_text", "demo_ui"]:
            self.assertEqual(set(zh[section]), set(en[section]))
            for key in zh[section]:
                self.assertEqual(set(re.findall(r"\{(\w+)\}", zh[section][key])),
                                 set(re.findall(r"\{(\w+)\}", en[section][key])))

    def test_lab_model_code_and_scenarios_match_across_languages(self):
        zh = portal.build_demo_html(language="zh")
        en = portal.build_demo_html(language="en")
        self.assertEqual(re.findall(r"<script>(.*?)</script>", zh, re.S), re.findall(r"<script>(.*?)</script>", en, re.S))
        scenarios = embedded(zh, "demo-scenarios")
        self.assertEqual(scenarios, embedded(en, "demo-scenarios"))
        for name, value in scenarios.items():
            self.assertEqual(value, json.loads((ROOT / "software/examples" / (name + ".json")).read_text(encoding="utf-8")))

    def test_market_records_have_both_explanations(self):
        data = json.loads((ROOT / "docs/data/mcs_controllers.json").read_text(encoding="utf-8"))
        self.assertEqual(set(data["languages"]), {"zh", "en"})
        for record in data["controllers"]:
            for key in ["vendor", "summary", "notes"]:
                self.assertTrue(record[key])
                self.assertTrue(record[key + "_en"])
        for source in data["sources"]:
            for key in ["publisher", "title"]:
                self.assertTrue(source[key + "_en"])

    def test_unsupported_language_is_rejected(self):
        with self.assertRaises(ScopeError):
            portal.build_html(language="unknown")

    def test_no_external_runtime_dependency_in_either_lab(self):
        for language in ["zh", "en"]:
            page = portal.build_demo_html(language=language)
            self.assertNotIn("fetch(", page)
            self.assertNotIn("<script src=", page)
            self.assertNotIn("localStorage", page)


if __name__ == "__main__":
    unittest.main()
