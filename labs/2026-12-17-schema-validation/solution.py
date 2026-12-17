"""Strict CSV validation: distinguish missing values from failed conversions."""
import csv
from decimal import Decimal, InvalidOperation
import io
import json
from pathlib import Path
import re

FIELDS = ['movie_id', 'runtime_minutes', 'rating']
MISSING = {'', '\\N'}


def validate(text):
    reader = csv.reader(io.StringIO(text))
    if next(reader, None) != FIELDS:
        raise ValueError('Expected exactly movie_id,runtime_minutes,rating in that order')
    accepted, rejected = [], []
    for line, cells in enumerate(reader, start=2):
        errors = []
        if len(cells) != len(FIELDS):
            rejected.append({'line': line, 'errors': ['row: wrong field count']})
            continue
        movie_id, runtime_raw, rating_raw = [v.strip() for v in cells]
        if not re.fullmatch(r'tt[0-9]+', movie_id):
            errors.append('movie_id: required tt-prefixed numeric ID')
        runtime = None
        if runtime_raw not in MISSING:
            if not re.fullmatch(r'[0-9]+', runtime_raw):
                errors.append('runtime_minutes: expected positive integer')
            else:
                runtime = int(runtime_raw)
                if runtime <= 0:
                    errors.append('runtime_minutes: must be positive')
        rating = None
        if rating_raw in MISSING:
            errors.append('rating: required')
        else:
            try:
                rating = Decimal(rating_raw)
                if not rating.is_finite() or not 0 <= rating <= 5:
                    errors.append('rating: expected finite value in [0, 5]')
            except InvalidOperation:
                errors.append('rating: invalid number')
        if errors:
            rejected.append({'line': line, 'errors': errors})
        else:
            accepted.append({'movie_id': movie_id, 'runtime_minutes': runtime,
                             'rating': float(rating)})
    return {'data_kind': 'synthetic', 'accepted_count': len(accepted),
            'rejected_count': len(rejected), 'accepted': accepted, 'rejected': rejected}


if __name__ == '__main__':
    print(json.dumps(validate(Path(__file__).with_name('fixture.csv').read_text()),
                     indent=2, allow_nan=False))
