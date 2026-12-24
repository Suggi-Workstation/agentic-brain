"""Tests of scripts/sources.py: the list of a text moves out and back without losing a character."""
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

PROGRAM = Path(__file__).resolve().parents[1] / "sources.py"
spec = importlib.util.spec_from_file_location("sources", PROGRAM)
sources = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sources)

LIST = '1. Kahneman, D. (1979). "Prospect Theory."\n   https://example.org/a [high]\n\n2. `library/x/y.md` -- why it matters. [medium]\n'
TOPIC = "---\nname: t\n---\n\n# A Claim\n\nText [1][2].\n\n```markdown\n## Sources\n\n1. An example\n```\n\n## Sources\n\n" + LIST + "\n## See Also\n\n- `a.md` -- b\n"
NOTE = "# A Note\n\nText [1].\n\n## Sources\n\n1. One. [high]\n"


class Sources(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)

    def put(self, name, text):
        path = self.dir / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def run_it(self, *args):
        return subprocess.run([sys.executable, "-I", str(PROGRAM), *map(str, args)], capture_output=True, text=True)

    def test_out_and_back_is_the_same_text(self):
        for name, text in (("t.md", TOPIC), ("n.md", NOTE)):
            path = self.put(name, text)
            self.assertTrue(sources.split(path))
            self.assertEqual(sources.whole(path), text)
            self.assertTrue(sources.join(path))
            self.assertEqual(path.read_text(), text)
        self.assertFalse((self.dir / "sources").exists())

    def test_the_text_keeps_a_link_and_the_list_every_entry(self):
        path = self.put("t.md", TOPIC)
        sources.split(path)
        text, listed = path.read_text(), sources.place(path).read_text()
        self.assertEqual(sources.place(path), self.dir / "sources/t-sources.md")
        self.assertIn("## Sources\n\n[Source list](sources/t-sources.md)\n\n## See Also\n", text)
        self.assertIn("1. An example", text)             # what stands in a code block is no list
        self.assertNotIn("Kahneman", text)
        self.assertTrue(listed.startswith("# Sources: A Claim\n") and listed.endswith(LIST))

    def test_another_way_to_read(self):
        path = self.put("t.md", TOPIC)
        sources.split(path)
        kept = {p.relative_to(self.dir): p.read_text() for p in (path, sources.place(path))}
        self.assertEqual(sources.whole("t.md", kept.__getitem__), TOPIC)

    def test_a_second_split_changes_nothing(self):
        path = self.put("t.md", TOPIC)
        sources.split(path)
        before = path.read_text(), sources.place(path).read_text()
        self.assertFalse(sources.split(path))
        self.assertEqual(before, (path.read_text(), sources.place(path).read_text()))

    def test_a_text_without_a_list_stays(self):
        for text in ("# A\n\nText.\n", "# A\n\n## Sources\n\nDescribed in the text above.\n"):
            path = self.put("a.md", text)
            self.assertFalse(sources.split(path))
            self.assertEqual((path.read_text(), sources.whole(path)), (text, text))

    def test_bullets_and_bracketed_numbers_are_lists_too(self):
        for listed in ("- `library/x/y.md` -- a\n- b\n", "[1] One. [high]\n\n[2] Two. [low]\n"):
            text = "# A\n\n## Sources\n\n" + listed
            path = self.put("a.md", text)
            self.assertTrue(sources.split(path))
            self.assertEqual(sources.whole(path), text)

    def test_a_link_relative_to_the_text_would_break(self):
        path = self.put("a.md", "# A\n\n## Sources\n\n1. [our rules](../AGENTS.md)\n")
        self.assertIn("repository root", self.run_it("split", path).stderr)

    def test_a_missing_or_broken_list_stops_and_changes_nothing(self):
        path = self.put("t.md", TOPIC)
        sources.split(path)
        text = path.read_text()
        sources.place(path).write_text("nonsense\n")
        self.assertIn("HALT", self.run_it("join", path).stderr)
        sources.place(path).unlink()
        self.assertIn("HALT", self.run_it("join", path).stderr)
        self.assertEqual(path.read_text(), text)
        self.assertIn("HALT", self.run_it("split", self.put("sources/x-sources.md", NOTE)).stderr)

    def test_check_names_every_kind_of_fault(self):
        good = self.put("good.md", NOTE)
        sources.split(good)
        self.assertEqual(self.run_it("check", self.dir).stdout, "PASS\n")
        self.put("inside.md", NOTE)
        self.put("lost.md", NOTE)
        sources.split(self.dir / "lost.md")
        sources.place(self.dir / "lost.md").unlink()
        self.put("sources/alone-sources.md", "# Sources: x\n\ny\n\n1. z\n")
        self.put("loose.md", "# L\n")
        self.put("sources/loose-sources.md", "# Sources: x\n\ny\n\n1. z\n")
        run = self.run_it("check", self.dir)
        self.assertEqual(run.returncode, 1)
        for name, words in (("inside.md", "run split"), ("lost.md", "missing or broken"), ("alone-sources.md", "without its text"),
                            ("loose-sources.md", "does not link")):
            self.assertRegex(run.stdout, r"%s: .*%s" % (name, words))
        self.assertEqual(len(run.stdout.splitlines()), 4)


if __name__ == "__main__":
    unittest.main()
