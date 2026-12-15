"""Compare SQLite NULL handling using only the standard library."""

import json
from pathlib import Path
import sqlite3


QUERY = """
SELECT
    COUNT(*) AS order_count,
    COUNT(amount_cents) AS known_amount_count,
    COUNT(CASE WHEN amount_cents IS NULL THEN 1 END) AS missing_amount_count,
    SUM(amount_cents) AS known_total_cents,
    COALESCE(SUM(amount_cents), 0) AS display_total_cents,
    AVG(amount_cents) AS known_average_cents,
    AVG(COALESCE(amount_cents, 0)) AS zero_imputed_average_cents,
    COUNT(CASE WHEN status = 'paid' THEN 1 END) AS paid_order_count,
    COUNT(CASE WHEN status = 'paid' AND amount_cents IS NULL THEN 1 END)
        AS paid_missing_amount_count,
    SUM(CASE WHEN status = 'paid' THEN amount_cents END) AS paid_known_total_cents,
    COUNT(CASE WHEN status IS NULL THEN 1 END) AS unknown_status_count
FROM orders
"""


def summarize(connection):
    """Keep missingness visible alongside aggregate values."""
    cursor = connection.execute(QUERY)
    return dict(zip((column[0] for column in cursor.description), cursor.fetchone()))


def run():
    with sqlite3.connect(':memory:') as connection:
        connection.executescript(Path(__file__).with_name('fixture.sql').read_text())
        return {
            'data_kind': 'synthetic',
            'summary': summarize(connection),
            'null_predicates': {
                'is_null_count': connection.execute(
                    'SELECT COUNT(*) FROM orders WHERE amount_cents IS NULL'
                ).fetchone()[0],
                'equals_null_count': connection.execute(
                    'SELECT COUNT(*) FROM orders WHERE amount_cents = NULL'
                ).fetchone()[0],
            },
        }


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
