"""Verify survivor policy and reproducibility independently of input order."""
import json
from pathlib import Path
import random
import unittest
from solution import analyze

FIXTURE = json.loads(Path(__file__).with_name('fixture.json').read_text())


class DedupTests(unittest.TestCase):
    def test_exact_duplicates_and_versions_are_different(self):
        result = analyze(FIXTURE)
        self.assertEqual((result['raw_count'], result['distinct_payload_count'],
                          result['business_event_count']), (8, 7, 4))
        self.assertEqual([r['source_id'] for r in result['selected']],
                         [202, 301, 402, 103])
        self.assertEqual([r['event_id'] for r in result['selected']],
                         ['B', 'C', 'D', 'A'])

    def test_reordering_input_keeps_identical_results(self):
        expected = analyze(FIXTURE)
        for seed in range(30):
            rows = list(FIXTURE)
            random.Random(seed).shuffle(rows)
            with self.subTest(seed=seed):
                self.assertEqual(analyze(rows), expected)

    def test_latest_version_wins_even_if_score_drops(self):
        result = analyze([[9, 'X', '2026-12-01T00:00:00Z', 100],
                          [1, 'X', '2026-12-02T00:00:00Z', 10]])
        self.assertEqual(result['selected'][0]['source_id'], 1)
        self.assertEqual(result['selected'][0]['score'], 10)

    def test_deduplicating_survivors_is_idempotent(self):
        selected = analyze(FIXTURE)['selected']
        rows = [[r['source_id'], r['event_id'], r['updated_at'], r['score']]
                for r in selected]
        self.assertEqual(analyze(rows)['selected'], selected)

    def test_empty_input(self):
        self.assertEqual(analyze([]), {'data_kind': 'synthetic', 'raw_count': 0,
                         'distinct_payload_count': 0, 'business_event_count': 0,
                         'selected': []})


if __name__ == '__main__':
    unittest.main(verbosity=2)
