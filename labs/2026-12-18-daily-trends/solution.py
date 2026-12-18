"""Aggregate offset-aware timestamps into complete local calendar days."""
from datetime import date, datetime, timedelta
import json
from pathlib import Path
import sqlite3
from zoneinfo import ZoneInfo

ZONE = ZoneInfo('America/Los_Angeles')


def local_day(timestamp):
    value = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError('Timestamp must contain a UTC offset')
    return value.astimezone(ZONE).date().isoformat()


def summarize(events, start, end):
    """Inclusive date range; input is assumed complete for that range.

    Rows are independent events; callers must deduplicate re-deliveries first.
    """
    first, last = date.fromisoformat(start), date.fromisoformat(end)
    start, end = first.isoformat(), last.isoformat()
    if first > last:
        raise ValueError('start must not be after end')
    dates = [(first + timedelta(days=i)).isoformat()
             for i in range((last-first).days+1)]
    normalized = []
    for event in events:
        amount = event['amount_cents']
        if type(amount) is not int or amount < 0:
            raise ValueError('amount_cents must be a nonnegative integer')
        normalized.append((local_day(event['timestamp']), amount))
    with sqlite3.connect(':memory:') as con:
        con.execute('CREATE TABLE calendar (day TEXT PRIMARY KEY)')
        con.execute('CREATE TABLE events (day TEXT, amount_cents INTEGER)')
        con.executemany('INSERT INTO calendar VALUES (?)', [(x,) for x in dates])
        con.executemany('INSERT INTO events VALUES (?, ?)', normalized)
        rows = con.execute('''SELECT c.day, COUNT(e.day), COALESCE(SUM(e.amount_cents),0)
            FROM calendar c LEFT JOIN events e ON e.day=c.day
            GROUP BY c.day ORDER BY c.day''').fetchall()
    output, previous, cumulative = [], None, 0
    for day, count, total in rows:
        cumulative += total
        output.append({'date': day, 'event_count': count, 'total_cents': total,
                       'cumulative_cents': cumulative,
                       'change_cents': None if previous is None else total-previous,
                       'change_percent': None if previous in (None,0)
                       else round(100*(total-previous)/previous, 2)})
        previous = total
    return {'data_kind': 'synthetic', 'timezone': ZONE.key,
            'coverage_assumption': 'Complete event capture for every requested date',
            'input_count': len(normalized), 'included_count': sum(x['event_count'] for x in output),
            'excluded_count': sum(not start <= d <= end for d, _ in normalized),
            'daily': output}


if __name__ == '__main__':
    fixture = json.loads(Path(__file__).with_name('fixture.json').read_text())
    print(json.dumps(summarize(fixture,'2026-12-13','2026-12-17'),indent=2))
