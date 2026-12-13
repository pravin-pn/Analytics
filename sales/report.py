"""Synthetic weekly net sales. No external dependencies."""
import csv
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path


def weekly(rows):
    seen = set()
    totals = defaultdict(Decimal)
    for row in rows:
        if row['id'] in seen:
            raise ValueError('Duplicate line')
        seen.add(row['id'])
        if row['status'] == 'posted':
            day = date.fromisoformat(row['date'])
            monday = day - timedelta(days=day.weekday())
            totals[monday.isoformat(), row['division']] += Decimal(row['amount'])
    return dict(totals)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--division', choices=['North', 'South'])
    division = parser.parse_args().division
    with Path(__file__).with_name('ledger.csv').open() as source:
        result = weekly(csv.DictReader(source))
    if division:
        result = {key: value for key, value in result.items() if key[1] == division}
    print(result, 'Total', sum(result.values()))
