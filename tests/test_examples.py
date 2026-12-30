from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from inspector.inspect import create_www


EXAMPLES = Path(__file__).resolve().parents[1] / "docs" / "examples"


class TestExamples(TestCase):
    def render(self, name):
        with TemporaryDirectory() as output:
            create_www(str(EXAMPLES / name), output)
            return {p.stem: p.read_text() for p in Path(output).glob("*.html")}

    def test_views_only(self):
        pages = self.render("views-only.json")
        self.assertIn("No speech detected", pages["views"])
        self.assertNotIn('href="transcript.html"', pages["index"])

    def test_station(self):
        pages = self.render("station.json")
        self.assertIn("file:///demo/station.mp4", pages["index"])
        self.assertIn("50.00%", pages["index"])
        self.assertIn("threshold", pages["views"])
        self.assertIn("platform", pages["timeframes"])
        self.assertIn("Next departure", pages["captions"])
        self.assertIn("Next stop, London.", pages["transcript"])
        self.assertIn("London", pages["entities"])
