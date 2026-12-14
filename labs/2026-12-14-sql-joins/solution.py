"""Compare join semantics on synthetic customers, orders and order tags."""
import json
from pathlib import Path
import sqlite3

HERE = Path(__file__).resolve().parent
QUERIES = {
    'inner_paid': '''SELECT c.customer_id, o.order_id, o.amount_cents
        FROM customers c INNER JOIN orders o ON o.customer_id=c.customer_id
        WHERE o.status='paid' ORDER BY c.customer_id, o.order_id''',
    'left_paid': '''SELECT c.customer_id, o.order_id, o.amount_cents
        FROM customers c LEFT JOIN orders o
        ON o.customer_id=c.customer_id AND o.status='paid'
        ORDER BY c.customer_id, o.order_id''',
    'fanout': '''SELECT o.order_id, o.amount_cents, t.tag
        FROM orders o JOIN order_tags t ON t.order_id=o.order_id
        WHERE o.status='paid' ORDER BY o.order_id, t.tag''',
    'unsafe_total': '''SELECT COALESCE(SUM(o.amount_cents),0) AS total_cents
        FROM orders o JOIN order_tags t ON t.order_id=o.order_id
        WHERE o.status='paid' ''',
    'safe_total': '''WITH tag_counts AS (
        SELECT order_id, COUNT(*) AS tag_count FROM order_tags GROUP BY order_id
        ) SELECT COALESCE(SUM(o.amount_cents),0) AS total_cents
        FROM orders o LEFT JOIN tag_counts t ON t.order_id=o.order_id
        WHERE o.status='paid' ''',
}


def connect():
    connection = sqlite3.connect(':memory:')
    connection.executescript((HERE/'fixture.sql').read_text())
    return connection


def run(connection):
    output = {}
    for name, sql in QUERIES.items():
        cursor = connection.execute(sql)
        columns = [col[0] for col in cursor.description]
        output[name] = [dict(zip(columns, row)) for row in cursor.fetchall()]
    return output


if __name__ == '__main__':
    con = connect()
    try:
        print(json.dumps({'dataset': 'synthetic_join_fixture', 'queries': run(con)}, indent=2))
    finally:
        con.close()
