"""Check frozen browser inputs and exact arithmetic against pinned real TSVs."""
import json
import os
from pathlib import Path
import random
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from reference_worker import reference_worker


def run():
    directory = os.environ.get('LI006E_SOURCE_DIR')
    if not directory:
        raise SystemExit('Set LI006E_SOURCE_DIR to the three original TSV files')
    rng = random.Random(2020)
    cases = []
    for country, currency in [('PL', 'PLN'), ('NL', 'EUR')]:
        costs = [None, '0', '0.000001', '10', '100', '1000', '999999999999.999999']
        for _ in range(250):
            value = rng.randrange(10**18)
            costs.append(f'{value//10**6}.{value%10**6:06d}')
        cases.extend([country, currency, 2020, cost] for cost in costs)
    js = "const api=require('./web/assets/js/dashboard.js');const cases=JSON.parse(require('fs').readFileSync(0,'utf8'));process.stdout.write(JSON.stringify(cases.map(args=>api.referenceWorker(...args))));"
    actual = json.loads(subprocess.check_output(['node', '-e', js], input=json.dumps(cases).encode(), cwd=ROOT))
    assert len(actual) == len(cases) == 514
    keys = {'version_id','kind','country','currency','year','annual_modeled_net','annual_proxy_paid_hours','modeled_net_per_paid_hour','equivalent_paid_hours','population_matched','calculation_eligible','production_eligible'}
    for args, result in zip(cases, actual):
        country, currency, year, cost = args
        expected = reference_worker(directory, country=country, currency=currency, year=year, cost=cost)
        assert set(result) == keys, (args, result)
        assert result == {key: expected[key] for key in keys}, (args, result, expected)
    print('514 real-source Python/JavaScript reference-worker cases PASS')


if __name__ == '__main__':
    run()
