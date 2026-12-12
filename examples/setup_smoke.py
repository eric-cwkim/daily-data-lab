"""Verify Python, SQLite and JSON using a tiny synthetic setup fixture."""

import json
import sqlite3


def main():
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute("CREATE TABLE sample (value INTEGER NOT NULL)")
        connection.executemany("INSERT INTO sample VALUES (?)", [(10,), (20,), (30,)])
        count, total = connection.execute("SELECT COUNT(*), SUM(value) FROM sample").fetchone()
        if (count, total) != (3, 60):
            raise RuntimeError("Unexpected SQLite aggregate result")
        print(json.dumps({"dataset": "synthetic_setup_fixture", "count": count,
                          "total": total, "status": "passed"}))
    finally:
        connection.close()


if __name__ == "__main__":
    main()
