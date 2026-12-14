import unittest
from solution import connect, run


class JoinChecks(unittest.TestCase):
    def setUp(self):
        self.con=connect()
        self.addCleanup(self.con.close)

    def test_inner_matches_only_paid_orders(self):
        self.assertEqual(run(self.con)['inner_paid'], [
            {'customer_id':1,'order_id':10,'amount_cents':1000},
            {'customer_id':1,'order_id':11,'amount_cents':2000}])

    def test_left_preserves_cancelled_only_and_no_order_customers(self):
        self.assertEqual(run(self.con)['left_paid'], [
            {'customer_id':1,'order_id':10,'amount_cents':1000},
            {'customer_id':1,'order_id':11,'amount_cents':2000},
            {'customer_id':2,'order_id':None,'amount_cents':None},
            {'customer_id':3,'order_id':None,'amount_cents':None}])

    def test_fanout_inflates_sum(self):
        result=run(self.con)
        self.assertEqual([r['order_id'] for r in result['fanout']], [10,10,11])
        self.assertEqual(result['unsafe_total'], [{'total_cents':4000}])
        self.assertEqual(result['safe_total'], [{'total_cents':3000}])

    def test_untagged_paid_order_is_preserved(self):
        self.con.execute("INSERT INTO orders VALUES (13,3,500,'paid')")
        self.assertEqual(run(self.con)['safe_total'], [{'total_cents':3500}])

    def test_equal_amounts_are_not_deduplicated(self):
        self.con.execute('UPDATE orders SET amount_cents=1000 WHERE order_id=11')
        self.assertEqual(run(self.con)['safe_total'], [{'total_cents':2000}])

    def test_no_orders_keeps_customers_and_zero_total(self):
        self.con.execute('DELETE FROM order_tags')
        self.con.execute('DELETE FROM orders')
        result=run(self.con)
        self.assertEqual(result['inner_paid'], [])
        self.assertEqual(len(result['left_paid']), 3)
        self.assertTrue(all(r['order_id'] is None for r in result['left_paid']))
        self.assertEqual(result['safe_total'], [{'total_cents':0}])


if __name__ == '__main__':
    unittest.main(verbosity=2)
