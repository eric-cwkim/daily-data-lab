import json
from pathlib import Path
import unittest
from solution import validate

HEADER = 'movie_id,runtime_minutes,rating\n'


class ValidationTests(unittest.TestCase):
    def test_fixture(self):
        r = validate(Path(__file__).with_name('fixture.csv').read_text())
        self.assertEqual((r['accepted_count'], r['rejected_count']), (3, 3))
        self.assertEqual([x['movie_id'] for x in r['accepted']], ['tt0001','tt0002','tt0005'])
        self.assertEqual([x['line'] for x in r['rejected']], [4,5,7])
        self.assertEqual(sum(len(x['errors']) for x in r['rejected']), 6)
        json.dumps(r, allow_nan=False)

    def test_bad_headers(self):
        for text in ['', 'movie_id,rating\n', 'movie_id,rating,rating\n',
                     'movie_id,runtime_minutes,rating,extra\n']:
            with self.subTest(text=text), self.assertRaises(ValueError):
                validate(text)

    def test_optional_missing_is_not_zero(self):
        for value in ['', '\\N', '  ']:
            self.assertIsNone(validate(HEADER+f'tt1,{value},5\n')['accepted'][0]['runtime_minutes'])
        self.assertEqual(validate(HEADER+'tt1,0,5\n')['rejected_count'], 1)

    def test_nonfinite_and_required_ratings(self):
        for value in ['NaN', 'Infinity', '-Infinity', '', '\\N', 'bad', '-0.1', '5.01']:
            with self.subTest(value=value):
                self.assertEqual(validate(HEADER+f'tt1,90,{value}\n')['rejected_count'], 1)

    def test_integer_conversion_does_not_truncate(self):
        for value in ['90.5','1e2','-1','True']:
            self.assertEqual(validate(HEADER+f'tt1,{value},3\n')['rejected_count'], 1)

    def test_boundaries_and_whitespace(self):
        r=validate(HEADER+' tt1 , 90 , 0 \ntt2,91,5\n')
        self.assertEqual([x['rating'] for x in r['accepted']], [0.0,5.0])
        self.assertEqual(r['accepted'][0]['runtime_minutes'], 90)

    def test_empty_and_malformed_rows(self):
        self.assertEqual(validate(HEADER)['accepted_count'], 0)
        self.assertEqual(validate(HEADER+'tt1,90\ntt2,90,4,extra\n')['rejected_count'], 2)


if __name__ == '__main__':
    unittest.main(verbosity=2)
