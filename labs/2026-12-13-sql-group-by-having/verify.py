"""Behavior checks with hand-calculated expected values, using only stdlib."""

import sqlite3
import unittest

from solution import HERE, query


class AggregationChecks(unittest.TestCase):
    def setUp(self):
        self.connection = sqlite3.connect(':memory:')
        self.connection.executescript((HERE / 'fixture.sql').read_text(encoding='utf-8'))
        self.addCleanup(self.connection.close)

    def test_exact_boundary_and_cancelled_orders(self):
        self.assertEqual(query(self.connection), [
            {'category': 'Robotics', 'paid_order_count': 2, 'total_cents': 13000},
            {'category': 'Analytics', 'paid_order_count': 2, 'total_cents': 10000},
        ])

    def test_one_cent_above_boundary(self):
        self.assertEqual(query(self.connection, min_total_cents=10001), [
            {'category': 'Robotics', 'paid_order_count': 2, 'total_cents': 13000},
        ])

    def test_count_threshold_excludes_groups(self):
        self.assertEqual(query(self.connection, min_orders=3), [])

    def test_empty_input(self):
        self.connection.execute('DELETE FROM orders')
        self.assertEqual(query(self.connection), [])

    def test_cancelled_only_input(self):
        self.connection.execute("UPDATE orders SET status = 'cancelled'")
        self.assertEqual(query(self.connection), [])

    def test_reordered_input_is_identical(self):
        rows = self.connection.execute('SELECT * FROM orders ORDER BY order_id DESC').fetchall()
        self.connection.execute('DELETE FROM orders')
        self.connection.executemany('INSERT INTO orders VALUES (?, ?, ?, ?)', rows)
        self.test_exact_boundary_and_cancelled_orders()

    def test_ties_have_alphabetical_order(self):
        self.connection.execute('DELETE FROM orders')
        self.connection.executemany('INSERT INTO orders VALUES (?, ?, ?, ?)', [
            (1, 'Beta', 5000, 'paid'), (2, 'Alpha', 5000, 'paid'),
            (3, 'Beta', 5000, 'paid'), (4, 'Alpha', 5000, 'paid'),
        ])
        self.assertEqual(query(self.connection), [
            {'category': 'Alpha', 'paid_order_count': 2, 'total_cents': 10000},
            {'category': 'Beta', 'paid_order_count': 2, 'total_cents': 10000},
        ])


if __name__ == '__main__':
    unittest.main(verbosity=2)
