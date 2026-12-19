import json
from pathlib import Path
import unittest
from solution import rank_rows, summarize

class RankingTests(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads(Path(__file__).with_name("fixture.json").read_text())

    def test_ties_and_rank_gaps(self):
        result = rank_rows(self.rows)
        self.assertEqual([(r["item_id"],r["row_number"],r["score_rank"]) for r in result],
                         [(101,1,1),(102,2,1),(103,3,3),(104,4,4),
                          (201,1,1),(202,2,2),(203,3,2)])

    def test_top_two_cutoff_includes_ties_only_for_rank(self):
        result = summarize(self.rows)
        self.assertEqual(result["top_two_rows"], [101,102,201,202])
        self.assertEqual(result["top_two_competition_ranks"], [101,102,201,202,203])

    def test_input_order_does_not_change_numbering(self):
        self.assertEqual(rank_rows(self.rows), rank_rows(list(reversed(self.rows))))

    def test_empty_and_singleton(self):
        self.assertEqual(rank_rows([]), [])
        self.assertEqual(rank_rows([["only",1,0]])[0],
                         dict(group_name="only",item_id=1,score=0,row_number=1,score_rank=1))

    def test_all_tied_scores_keep_equal_rank(self):
        ranked = rank_rows([["A",3,-5],["A",1,-5],["A",2,-5]])
        self.assertEqual([r["item_id"] for r in ranked], [1,2,3])
        self.assertEqual([r["score_rank"] for r in ranked], [1,1,1])

if __name__ == "__main__":
    unittest.main(verbosity=2)
