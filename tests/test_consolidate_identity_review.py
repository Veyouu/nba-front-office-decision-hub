import unittest

from src.consolidate_identity_review import consolidate


def base(name, candidate=""):
    return {"season": "2024-25", "salary_name": name, "salary_team": "ABC",
            "candidate_nba_id": candidate, "team_evidence": "not_checked"}


class IdentityReviewTests(unittest.TestCase):
    def test_conflicts_collisions_and_unmatched_are_visible(self):
        rows = [base("A", "1"), base("B", "1"), base("C", "2"), base("D")]
        lead = {"season": "2024-25", "salary_name": "C", "salary_team": "ABC", "id": "3"}
        arc = [{"season": "2024-25", "player_id": "1"}]
        result = consolidate(rows, [("other", [lead], "id")], arc)
        self.assertEqual([r["same_player_season_collision"] for r in result], ["yes", "yes", "no", "no"])
        self.assertEqual(result[2]["candidate_ids"], "2|3")
        self.assertEqual(result[2]["candidate_in_arc_same_season"], "unknown")
        self.assertEqual(result[3]["candidate_count"], 0)
        self.assertTrue(all(r["status"] == "candidate_only_not_approved" for r in result))

    def test_rejects_duplicate_base_or_arc_keys(self):
        with self.assertRaises(ValueError):
            consolidate([base("A"), base("A")], [], [])
        with self.assertRaises(ValueError):
            consolidate([base("A")], [], [{"season": "2024-25", "player_id": "1"}] * 2)

    def test_rejects_lead_outside_base(self):
        lead = {"season": "2024-25", "salary_name": "B", "salary_team": "ABC", "id": "1"}
        with self.assertRaises(ValueError):
            consolidate([base("A")], [("other", [lead], "id")], [])


if __name__ == "__main__":
    unittest.main()
