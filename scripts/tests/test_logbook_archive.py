"""Archive regressions use disposable logs, never a repository's live logbook."""

from contextlib import redirect_stdout
import importlib.util
import io
from pathlib import Path
import re
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "logbook-archive.py"


class LogbookArchiveTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="logbook-archive-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        spec = importlib.util.spec_from_file_location("archive_under_test", SCRIPT)
        assert spec is not None and spec.loader is not None
        self.archive = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.archive)
        setattr(self.archive, "ARCHIVE_DIR", str(self.root / "archive"))
        self.log = self.root / "activity.log"
        self.header = "<!-- Disposable log fixture. -->\n\n"

    @staticmethod
    def entry(number, lines):
        return f"## [ENT-{number:03d}] | fixture\n" + f"Fixture body {number}.\n" * (lines - 1)

    def write(self, *entries):
        self.log.write_text(self.header + "\n".join(entries), encoding="ascii")

    def process(self):
        with redirect_stdout(io.StringIO()):
            return self.archive.process_log(str(self.log))

    def archived(self):
        files = list((self.root / "archive").glob("*.log"))
        self.assertEqual(len(files), 1)
        return files[0].read_text(encoding="ascii")

    @staticmethod
    def ids(text):
        return [int(n) for n in re.findall(r"^## \[ENT-(\d+)\]", text, re.M)]

    def test_the_oldest_entries_at_the_bottom_move_out(self):
        self.write(*(self.entry(n, 50) for n in range(20, 8, -1)))

        self.assertTrue(self.process())
        active = self.log.read_text(encoding="ascii")
        self.assertTrue(active.startswith(self.header + "## [ENT-020]"))
        self.assertLessEqual(active.count("\n"), self.archive.TARGET_LINES)
        old = self.archived()
        self.assertEqual(self.ids(active) + self.ids(old), list(range(20, 8, -1)))
        for n in range(9, 21):
            self.assertEqual((active + old).count(self.entry(n, 50)), 1)
        self.assertIn("ENT-009 to ENT-", old)
        self.assertFalse(self.process())

    def test_an_entry_added_at_the_bottom_is_put_on_top_and_not_archived(self):
        self.write(self.entry(8, 20), self.entry(7, 20), self.entry(9, 3))

        self.assertTrue(self.process())
        self.assertEqual(self.log.read_text(encoding="ascii"),
                         self.header + "\n".join((self.entry(9, 3), self.entry(8, 20), self.entry(7, 20))))
        self.assertFalse((self.root / "archive").exists())
        self.assertFalse(self.process())

    def test_an_overlong_log_in_the_old_order_keeps_its_newest_entries(self):
        self.write(self.entry(587, self.archive.MAX_LINES), self.entry(588, 20), self.entry(589, 20))

        self.assertTrue(self.process())
        self.assertEqual(self.log.read_text(encoding="ascii"),
                         self.header + self.entry(589, 20) + "\n" + self.entry(588, 20))
        self.assertIn(self.entry(587, self.archive.MAX_LINES), self.archived())

    def test_a_second_run_on_the_same_day_joins_the_archive_of_the_day(self):
        self.write(*(self.entry(n, 100) for n in range(6, 0, -1)))
        self.assertTrue(self.process())
        path = next((self.root / "archive").glob("*.log"))
        first = self.ids(path.read_text())
        # An archive in the older form: oldest first, a mark before each later part.
        path.write_text("<!-- old head -->\n\n" + self.entry(1, 100) + "\n<!-- Appended x -- ENT-002 to ENT-003 -->\n\n"
                        + "\n".join(self.entry(n, 100) for n in sorted(first)[1:]), encoding="ascii")
        self.write(*(self.entry(n, 100) for n in range(10, max(first), -1)))

        self.assertTrue(self.process())
        old = self.archived()
        self.assertEqual(self.ids(self.log.read_text()) + self.ids(old), list(range(10, 0, -1)))
        self.assertNotIn("Appended", old)
        self.assertEqual(old.count("<!--"), 1)
        for n in self.ids(old):
            self.assertEqual(old.count(self.entry(n, 100)), 1)

    def test_oversized_newest_entry_remains_active_with_latest_counter(self):
        newest = self.entry(589, self.archive.TARGET_LINES + 1)
        old = self.entry(588, self.archive.MAX_LINES)
        self.write(newest, old)

        self.assertTrue(self.process())
        self.assertEqual(self.log.read_text(encoding="ascii"), self.header + newest)
        contents = self.archived()
        self.assertIn(old, contents)
        self.assertNotIn(newest, contents)
        self.assertFalse(self.process())
        self.assertEqual(self.archived(), contents)

    def test_single_oversized_entry_is_left_intact_without_an_archive(self):
        original = self.header + self.entry(589, self.archive.MAX_LINES + 1)
        self.log.write_text(original, encoding="ascii")

        self.assertFalse(self.process())
        self.assertEqual(self.log.read_text(encoding="ascii"), original)
        self.assertFalse((self.root / "archive").exists())


if __name__ == "__main__":
    unittest.main()
