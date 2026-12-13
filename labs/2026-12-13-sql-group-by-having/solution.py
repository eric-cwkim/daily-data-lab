"""Run a GROUP BY/HAVING query on a small, synthetic SQLite fixture."""

import json
from pathlib import Path
import sqlite3

HERE = Path(__file__).resolve().parent
QUERY = (HERE / 'solution.sql').read_text(encoding='utf-8')


def query(connection, min_orders=2, min_total_cents=10000):
    cursor = connection.execute(QUERY, {
        'min_orders': min_orders, 'min_total_cents': min_total_cents,
    })
    columns = [item[0] for item in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def main():
    connection = sqlite3.connect(':memory:')
    try:
        connection.executescript((HERE / 'fixture.sql').read_text(encoding='utf-8'))
        result = {
            'dataset': 'synthetic_orders',
            'input_rows': connection.execute('SELECT COUNT(*) FROM orders').fetchone()[0],
            'parameters': {'min_orders': 2, 'min_total_cents': 10000},
            'rows': query(connection),
        }
        print(json.dumps(result, indent=2))
    finally:
        connection.close()


if __name__ == '__main__':
    main()
