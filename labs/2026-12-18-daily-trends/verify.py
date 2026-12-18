import json
from pathlib import Path
import unittest
from solution import local_day, summarize


class DailyTrendTests(unittest.TestCase):
    def test_fixture_and_calendar_changes(self):
        rows=json.loads(Path(__file__).with_name('fixture.json').read_text())
        result=summarize(rows,'2026-12-13','2026-12-17')
        self.assertEqual((result['included_count'],result['excluded_count']), (6,2))
        days=result['daily']
        self.assertEqual([x['event_count'] for x in days],[2,1,0,2,1])
        self.assertEqual([x['total_cents'] for x in days],[1500,2000,0,1000,500])
        self.assertEqual([x['cumulative_cents'] for x in days],[1500,3500,3500,4500,5000])
        self.assertEqual([x['change_cents'] for x in days],[None,500,-2000,1000,-500])
        self.assertEqual([x['change_percent'] for x in days],[None,33.33,-100.0,None,-50.0])

    def test_empty_input_keeps_calendar(self):
        result=summarize([],'2026-12-13','2026-12-15')
        self.assertEqual([x['event_count'] for x in result['daily']],[0,0,0])
        self.assertTrue(all(x['change_percent'] is None for x in result['daily']))

    def test_midnight_and_explicit_offset(self):
        self.assertEqual(local_day('2026-12-14T07:59:59Z'),'2026-12-13')
        self.assertEqual(local_day('2026-12-14T08:00:00Z'),'2026-12-14')
        self.assertEqual(local_day('2026-12-14T00:00:00-08:00'),'2026-12-14')

    def test_dst_uses_zone_rules_not_fixed_offset(self):
        self.assertEqual(local_day('2026-07-01T07:00:00Z'),'2026-07-01')
        for value in ['2026-03-08T09:59:59Z','2026-03-08T10:00:00Z']:
            self.assertEqual(local_day(value),'2026-03-08')
        events=[{'timestamp':t,'amount_cents':100} for t in
                ['2026-11-01T08:30:00Z','2026-11-01T09:30:00Z']]
        self.assertEqual(summarize(events,'2026-11-01','2026-11-01')['daily'][0]['event_count'],2)

    def test_invalid_inputs_fail_explicitly(self):
        for t in ['bad','2026-02-30T00:00:00Z','2026-12-13T12:00:00']:
            with self.assertRaises(ValueError): local_day(t)
        for amount in [-1,True,1.5]:
            with self.assertRaises(ValueError):
                summarize([{'timestamp':'2026-12-13T08:00:00Z','amount_cents':amount}],
                          '2026-12-13','2026-12-13')
        with self.assertRaises(ValueError): summarize([],'2026-12-14','2026-12-13')

    def test_leap_day_and_valid_zero_amount(self):
        result=summarize([{'timestamp':'2024-02-29T08:00:00Z','amount_cents':0}],
                         '2024-02-28','2024-03-01')
        self.assertEqual([x['date'] for x in result['daily']],['2024-02-28','2024-02-29','2024-03-01'])
        self.assertEqual([x['event_count'] for x in result['daily']],[0,1,0])

    def test_basic_iso_range_is_normalized(self):
        events=[{'timestamp':'2026-12-13T08:00:00Z','amount_cents':100}]
        self.assertEqual(summarize(events,'20261213','20261213'),
                         summarize(events,'2026-12-13','2026-12-13'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
