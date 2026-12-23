"""The drawn diagrams must be current, fit their boxes and share one geometry."""

import contextlib
import io
from pathlib import Path
import re
import tempfile
import unittest
from unittest import mock
import xml.etree.ElementTree as ET

import draw_diagrams

SVG = "{http://www.w3.org/2000/svg}"


def geometry(svg):
    """Return the shapes of a drawing without its texts and code highlights."""
    return [(node.tag, node.get("x"), node.get("y"), node.get("width"), node.get("d"), node.get("cx"))
            for node in ET.fromstring(svg).iter()
            if node.tag.removeprefix(SVG) in ("rect", "path", "circle")]


class DrawDiagramsTests(unittest.TestCase):
    def run_main(self, *arguments):
        output, errors = io.StringIO(), io.StringIO()
        with mock.patch("sys.argv", ["draw_diagrams.py", *arguments]), \
                contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
            status = draw_diagrams.main()
        return status, output.getvalue() + errors.getvalue()

    def test_tracked_diagrams_are_current_and_texts_fit(self):
        status, output = self.run_main("--check")
        self.assertEqual(status, 0, output)

    def test_languages_share_the_geometry_but_not_the_texts(self):
        for name in draw_diagrams.DIAGRAMS:
            with self.subTest(name):
                english = draw_diagrams.draw(name, "en").svg()
                japanese = draw_diagrams.draw(name, "ja").svg()
                self.assertEqual(geometry(english), geometry(japanese))
                self.assertIsNone(re.search("[\u3040-\u30ff\u4e00-\u9fff]", english))
                self.assertIsNotNone(re.search("[\u3040-\u30ff\u4e00-\u9fff]", japanese))

    def test_update_repairs_what_check_rejects(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "docs/diagrams"
            output.mkdir(parents=True)
            source = Path(directory) / draw_diagrams.EXAMPLE
            source.parent.mkdir(parents=True)
            for suffix in (".sv", ".expected"):
                text = (draw_diagrams.ROOT / (draw_diagrams.EXAMPLE + suffix)).read_text(encoding="utf-8")
                source.with_suffix(suffix).write_text(text, encoding="utf-8")
            with mock.patch.object(draw_diagrams, "ROOT", Path(directory)), \
                    mock.patch.object(draw_diagrams, "OUTPUT", output):
                self.assertEqual(self.run_main("--check", "test-anatomy")[0], 1)
                self.assertEqual(self.run_main("--update", "test-anatomy")[0], 0)
                self.assertEqual(self.run_main("--check", "test-anatomy")[0], 0)
                self.assertEqual(len(list(output.iterdir())), 2)
                design = source.with_suffix(".sv")
                design.write_text(design.read_text(encoding="utf-8").replace("source = 40", "source = 41"),
                                  encoding="utf-8")
                status, message = self.run_main("--check", "test-anatomy")
                self.assertEqual(status, 1)
                self.assertIn("docs/diagrams/test-anatomy.en.svg is stale", message)

    def test_wide_text_and_ambiguous_marks_are_reported(self):
        drawing = draw_diagrams.Doc("wide", "en", 100, "title", "description")
        drawing.box(0, 0, 60, 40, "A heading that cannot fit")
        self.assertEqual(len(drawing.problems), 1)
        for source in (["int a;", "int b;"], ["logic a;"]):
            with self.assertRaises(ValueError):
                draw_diagrams.mark_lines(source, {"int": 1})


if __name__ == "__main__":
    unittest.main()
