import importlib.util
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("library_check", ROOT / "scripts/library-check.py")
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)
TEMPLATE = (ROOT / "governance/template-library.md").read_text(encoding="utf-8")
SHORT = "This plain sentence has about ten words in it now [1]. "
LONG = "This one " + "runs on " * 22 + "and ends here [2]. "


def topic(core=2400, sentence=SHORT, cite="", links="library/a/b.md", sources=15):
    def fill(words):
        return sentence * (words // len(sentence.split()) + 1)
    used = "".join("[%d]" % n for n in range(1, sources + 1))
    return ("---\nname: x\nid: 20260101T000000Z\ntier: library-topic\ndomain: a\nauthor: Librarian\ntags: [x]\nlinks: [%s]\n---\n\n"
            "# X -- A claim\n\nOpening %s.%s\n\n## Background\n\n%s\n\n## Core Concepts\n\n%s\n\n## Evidence\n\n%s\n\n## Implications\n\n%s\n\n"
            "## Sources\n\n%s\n\n## See Also\n\n- `library/a/b.md` -- b\n") % (
                links, used, cite, fill(700), fill(core), fill(1000), fill(1000),
                "\n\n".join("%d. Work %d. [high]" % (n, n) for n in range(1, sources + 1)))


class LibraryCheck(unittest.TestCase):
    def setUp(self):
        self.brain = tempfile.TemporaryDirectory()
        self.addCleanup(self.brain.cleanup)
        folder = pathlib.Path(self.brain.name) / "library/a"
        folder.mkdir(parents=True)
        (folder / "b.md").write_text("b\n")

    def failed(self, text, old=None):
        return [m for r, m in tool.check(text, TEMPLATE, self.brain.name, old) if r == "FAIL"]

    def test_a_sound_topic_passes(self):
        self.assertEqual(self.failed(topic()), [])

    def test_each_rule_catches_its_fault(self):
        for text, word in ((topic(core=300), "Core Concepts"), (topic(core=6000), "body length"), (topic(sentence=LONG), "sentences"),
                           (topic(cite="[999]"), "citations resolve"), (topic(sources=7), "sources"), (topic(links="library/a/none.md"), "cross-references"),
                           (topic().replace("claim", "cla\u00efm"), "plain ASCII"), (topic() + "\n## More\n\ntext\n", "section order"),
                           (topic().replace("author: Librarian\n", ""), "creation fields")):
            self.assertTrue(any(word in m for m in self.failed(text)), word)

    def test_a_sentence_may_start_with_italics_or_code(self):
        for start in ("*Media* ", "`code` ", "_Media_ "):
            words, average, over = tool.reading((start + "runs on for about twenty words and then " * 4 + "it ends here. ") * 3, 40)
            self.assertEqual(over, 0, start)

    def test_strong_lists_absolute_cited_sentences_and_in_a_review_only_the_new_ones(self):
        plain, old, new = "Clients should ask first [1].", "Servers must answer [2].", "This eliminates variance [3]."
        text = topic(cite=" " + " ".join((plain, old, new, "All of this is my own view.")))
        self.assertEqual(tool.strong(text), [old, new])
        self.assertEqual(tool.strong(text, topic(cite=" " + old.replace("[2]", "[7]"))), [new])

    def test_a_review_that_replaces_most_of_the_old_text_gets_a_note_not_a_failure(self):
        old = topic()
        def line(new):
            return [r for r in tool.check(new, TEMPLATE, self.brain.name, old) if r[1].startswith("old text:")]
        self.assertEqual([r[0] for r in line(old.replace("[1]", "[2]"))], ["PASS"])
        self.assertEqual([r[0] for r in line(old.replace("This plain", "That simple"))], ["NOTE"])
        self.assertFalse([r for r in tool.check(old, TEMPLATE, self.brain.name) if r[1].startswith("old text:")])

    def test_bounds_apply_to_writing_and_review_including_optional_prose(self):
        for total in (4999, 5000, 6000, 6001):
            draft = topic(core=1500)
            n = tool.reading(tool.before_sources(draft), 40)[0]
            extra = ('word word here. ' * ((total - n) // 3) + 'word ' * ((total - n) % 3)).strip()
            draft = draft.replace('## Sources', '## Criticisms\n\n' + extra + '\n\n## Sources')
            for old in (None, topic(core=7000)):
                self.assertEqual(bool(self.failed(draft, old)), not 5000 <= total <= 6000, total)
        for count in (14, 15, 20, 21):
            for old in (None, topic(sources=25)):
                self.assertEqual(bool(self.failed(topic(sources=count), old)), not 15 <= count <= 20, count)

    def test_orphans_inflation_missing_ratings_and_duplicate_entries_fail(self):
        for invalid in (topic().replace('[15]', ''), topic().replace('15. Work 15.', '15. Work 14.'),
                        topic().replace('1. Work 1. [high]', '1. Work 1. [high] [high]').replace('2. Work 2. [high]', '2. Work 2.'),
                        topic().replace('[high]', '[low]', 10), topic().replace('## Background', '## Overview'),
                        topic().replace('## Evidence', '## Evidence\n\n## Evidence')):
            for old in (None, topic()):
                self.assertTrue(self.failed(invalid, old))
        self.assertFalse(self.failed(topic().replace('Core Concepts', 'Core Principles').replace('## Evidence', '## Empirical Support')))

    def test_sentence_rule_and_hard_body_limit_are_separate(self):
        long = topic(core=6000)
        self.assertTrue(any("body length" in m for m in self.failed(long, old=long)))
        self.assertTrue(any("sentences" in m for m in self.failed(topic(sentence=LONG), old=topic())))


if __name__ == "__main__":
    unittest.main()
