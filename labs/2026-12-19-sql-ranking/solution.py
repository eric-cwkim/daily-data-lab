"""Compare tie-preserving ranks with deterministic row numbers (synthetic data)."""
import json
from pathlib import Path
import sqlite3

def rank_rows(rows):
    """Rows are (group_name, unique integer item_id, integer score)."""
    with sqlite3.connect(":memory:") as db:
        db.row_factory = sqlite3.Row
        db.execute("""CREATE TABLE scores (
            group_name TEXT NOT NULL, item_id INTEGER PRIMARY KEY,
            score INTEGER NOT NULL)""")
        db.executemany("INSERT INTO scores VALUES (?, ?, ?)", rows)
        return [dict(row) for row in db.execute("""
            SELECT group_name, item_id, score,
                ROW_NUMBER() OVER (
                    PARTITION BY group_name ORDER BY score DESC, item_id
                ) AS row_number,
                RANK() OVER (
                    PARTITION BY group_name ORDER BY score DESC
                ) AS score_rank
            FROM scores ORDER BY group_name, row_number
        """)]

def summarize(rows):
    ranked = rank_rows(rows)
    return {
        "data_kind": "synthetic",
        "ranked": ranked,
        "top_two_rows": [r["item_id"] for r in ranked if r["row_number"] <= 2],
        "top_two_competition_ranks": [r["item_id"] for r in ranked if r["score_rank"] <= 2],
    }

if __name__ == "__main__":
    rows = json.loads(Path(__file__).with_name("fixture.json").read_text())
    print(json.dumps(summarize(rows), indent=2))
