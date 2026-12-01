"""Offline smoke tests for the standalone RSS collection component."""

import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import news48_dump as collector


class NewsCollectorTests(unittest.TestCase):
    def test_parse_publication_time(self):
        article = {"published": "2025-10-31T12:00:00Z"}
        parsed = collector._parse_date(article)
        self.assertEqual(parsed, datetime(2025, 10, 31, 12, 0, tzinfo=timezone.utc))

    def test_cutoff_and_missing_dates(self):
        sample = [
            {"title": "Recent", "link": "https://example.org/a", "published": "2025-10-31T12:00:00Z"},
            {"title": "Old", "link": "https://example.org/b", "published": "2025-10-01T12:00:00Z"},
            {"title": "Undated", "link": "https://example.org/c"},
        ]
        cutoff = datetime(2025, 10, 15, tzinfo=timezone.utc)
        with patch.object(collector, "parse_feed", return_value=("Example", sample)):
            result = collector.collect_feed("https://example.org/feed", cutoff)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].title, "Recent")
        self.assertEqual(result[0].source, "Example")

    def test_json_export(self):
        article = collector.Article(
            title="Example",
            url="https://example.org/news",
            source="Test feed",
            published_utc=datetime(2025, 10, 31, tzinfo=timezone.utc),
            summary="Synthetic test only",
        )
        with tempfile.TemporaryDirectory() as directory:
            p = collector.save_articles_json([article], Path(directory))
            data = json.loads(p.read_text(encoding="utf-8"))
            self.assertEqual(data["articles"][0]["title"], "Example")
            self.assertEqual(data["articles"][0]["source"], "Test feed")

    def test_minimal_yaml_is_loadable(self):
        feeds = collector.load_feeds_from_yaml(ROOT / "configs" / "sources_minimal.yaml")
        self.assertGreaterEqual(len(feeds), 2)


if __name__ == "__main__":
    unittest.main()
