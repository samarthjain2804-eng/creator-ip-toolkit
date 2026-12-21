import unittest

from creator_ip_toolkit import (
    clearance_checklist,
    make_split_sheet,
    parse_contributor,
    takedown_notice,
)


class SplitSheetTests(unittest.TestCase):
    def test_valid_split_sheet(self):
        sheet = make_split_sheet(
            "Midnight in Powai",
            [parse_contributor("Asha Rao:50"), parse_contributor("Dev Mehta:50:Producer")],
        )
        self.assertIn("Midnight in Powai", sheet)
        self.assertIn("Asha Rao", sheet)
        self.assertIn("50%", sheet)

    def test_splits_must_total_100(self):
        with self.assertRaises(ValueError):
            make_split_sheet("Song", [parse_contributor("Asha Rao:60")])

    def test_duplicate_contributors_rejected(self):
        with self.assertRaises(ValueError):
            make_split_sheet(
                "Song",
                [parse_contributor("Asha Rao:50"), parse_contributor("asha rao:50")],
            )


class ClearanceTests(unittest.TestCase):
    def test_master_and_composition_both_flagged(self):
        items = clearance_checklist(
            uses_master=True, recognisable=True, commercial=True
        )
        joined = " ".join(items).casefold()
        self.assertIn("master", joined)
        self.assertIn("composition", joined)
        self.assertIn("commercial", joined)


class TakedownTests(unittest.TestCase):
    def test_notice_contains_work_and_url(self):
        notice = takedown_notice(
            owner="Asha Rao",
            work="Midnight in Powai",
            url="https://example.com/upload",
        )
        self.assertIn("Midnight in Powai", notice)
        self.assertIn("https://example.com/upload", notice)

    def test_empty_fields_rejected(self):
        with self.assertRaises(ValueError):
            takedown_notice(owner="", work="Song", url="https://example.com")


if __name__ == "__main__":
    unittest.main()
