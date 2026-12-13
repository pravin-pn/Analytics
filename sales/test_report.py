import csv
import unittest
from pathlib import Path
from report import weekly


class Sales(unittest.TestCase):
    def setUp(self):
        with Path(__file__).with_name('ledger.csv').open() as source:
            self.rows = list(csv.DictReader(source))

    def test_totals(self):
        self.assertEqual(weekly(self.rows), {('2027-01-04', 'North'): 90, ('2027-01-04', 'South'): 60})

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            weekly(self.rows * 2)

    def test_sunday(self):
        self.assertEqual(weekly([dict(self.rows[0], date='2027-01-10')]), {('2027-01-04', 'North'): 100})
