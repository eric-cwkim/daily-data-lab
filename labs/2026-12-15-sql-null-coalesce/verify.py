"""Check business distinctions that can disappear in aggregate reports."""

import sqlite3
import unittest

from solution import run, summarize


class NullAggregationTests(unittest.TestCase):
    def summary_for(self, rows):
        with sqlite3.connect(':memory:') as connection:
            connection.execute('CREATE TABLE orders (status TEXT, amount_cents INTEGER)')
            connection.executemany('INSERT INTO orders VALUES (?, ?)', rows)
            return summarize(connection)

    def test_fixture_distinguishes_missing_zero_and_paid(self):
        self.assertEqual(run()['summary'], {
            'order_count': 6, 'known_amount_count': 4, 'missing_amount_count': 2,
            'known_total_cents': 2400, 'display_total_cents': 2400,
            'known_average_cents': 600.0, 'zero_imputed_average_cents': 400.0,
            'paid_order_count': 3, 'paid_missing_amount_count': 1,
            'paid_known_total_cents': 1200, 'unknown_status_count': 1,
        })

    def test_null_requires_is_null(self):
        self.assertEqual(run()['null_predicates'],
                         {'is_null_count': 2, 'equals_null_count': 0})

    def test_all_unknown_amounts_remain_unknown(self):
        result = self.summary_for([('paid', None), ('paid', None)])
        self.assertIsNone(result['known_total_cents'])
        self.assertIsNone(result['paid_known_total_cents'])
        self.assertIsNone(result['known_average_cents'])
        self.assertEqual(result['display_total_cents'], 0)
        self.assertEqual(result['zero_imputed_average_cents'], 0.0)
        self.assertEqual(result['paid_missing_amount_count'], 2)

    def test_empty_input_is_not_zero_valued_observations(self):
        result = self.summary_for([])
        self.assertEqual(result['order_count'], 0)
        self.assertEqual(result['paid_order_count'], 0)
        self.assertEqual(result['display_total_cents'], 0)
        self.assertIsNone(result['known_total_cents'])
        self.assertIsNone(result['zero_imputed_average_cents'])

    def test_true_zero_is_known_and_counted(self):
        result = self.summary_for([('paid', 0), ('paid', None)])
        self.assertEqual(result['known_amount_count'], 1)
        self.assertEqual(result['missing_amount_count'], 1)
        self.assertEqual(result['paid_known_total_cents'], 0)
        self.assertEqual(result['known_average_cents'], 0.0)

    def test_nonpaid_and_unknown_status_are_not_paid(self):
        result = self.summary_for([('pending', 100), (None, 200)])
        self.assertEqual(result['paid_order_count'], 0)
        self.assertEqual(result['paid_missing_amount_count'], 0)
        self.assertIsNone(result['paid_known_total_cents'])
        self.assertEqual(result['unknown_status_count'], 1)
        self.assertEqual(result['known_total_cents'], 300)


if __name__ == '__main__':
    unittest.main(verbosity=2)
