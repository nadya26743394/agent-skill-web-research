import pathlib
import sys
import unittest

sys.path.insert(
    0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts")
)

from research_brief import build_brief  # noqa: E402


class BuildBriefTests(unittest.TestCase):
    def test_includes_question_and_date(self):
        brief = build_brief("How do solid-state batteries work?", "2026-12-30")
        self.assertIn("How do solid-state batteries work?", brief)
        self.assertIn("2026-12-30", brief)

    def test_has_core_sections(self):
        brief = build_brief("Anything", "2026-12-30")
        for heading in ("## Sources opened", "## Findings", "## Caveats"):
            self.assertIn(heading, brief)

    def test_rejects_empty_question(self):
        with self.assertRaises(ValueError):
            build_brief("   ", "2026-12-30")


if __name__ == "__main__":
    unittest.main()
