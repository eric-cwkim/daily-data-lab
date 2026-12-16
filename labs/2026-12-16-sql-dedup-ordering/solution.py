"""Synthetic SQLite deduplication with explicit survivor and output order."""
import json
from pathlib import Path
import sqlite3

SCHEMA = '''CREATE TABLE events (
    source_id INTEGER PRIMARY KEY,
    event_id TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    score INTEGER NOT NULL
)'''
QUERY = '''SELECT e.source_id, e.event_id, e.updated_at, e.score
FROM events AS e
WHERE NOT EXISTS (
    SELECT 1 FROM events AS newer
    WHERE newer.event_id = e.event_id
      AND (newer.updated_at > e.updated_at
           OR (newer.updated_at = e.updated_at AND newer.source_id > e.source_id))
)
ORDER BY e.score DESC, e.event_id COLLATE BINARY ASC'''


def analyze(rows):
    """Rows: stable source ID, business event ID, canonical UTC timestamp, score."""
    with sqlite3.connect(':memory:') as connection:
        connection.execute(SCHEMA)
        connection.executemany('INSERT INTO events VALUES (?, ?, ?, ?)', rows)
        raw_count = connection.execute('SELECT COUNT(*) FROM events').fetchone()[0]
        distinct_count = connection.execute('''SELECT COUNT(*) FROM (
            SELECT DISTINCT event_id, updated_at, score FROM events
        )''').fetchone()[0]
        selected = [dict(zip(('source_id', 'event_id', 'updated_at', 'score'), row))
                    for row in connection.execute(QUERY)]
    return {'data_kind': 'synthetic', 'raw_count': raw_count,
            'distinct_payload_count': distinct_count,
            'business_event_count': len(selected), 'selected': selected}


if __name__ == '__main__':
    rows = json.loads(Path(__file__).with_name('fixture.json').read_text())
    print(json.dumps(analyze(rows), indent=2))
