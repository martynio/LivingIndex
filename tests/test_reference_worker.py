import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from reference_worker import EARN_HEADER, parse_tsv, reference_worker

KEY = 'A,NAC,NET,P1_NCH_AW100,PL'
HEADER = EARN_HEADER + '\t2020 \n'


class ReferenceWorkerTests(unittest.TestCase):
    def test_parser(self):
        self.assertEqual(str(parse_tsv((HEADER + KEY + '\t12.34 \n').encode(), EARN_HEADER, {KEY})[KEY]), '12.34')

    def test_bad_rows(self):
        for row in ['', KEY + '\t: \n', KEY + '\t12 p\n', KEY + '\t0\n', KEY + '\t-1\n', KEY + '\t1\n' + KEY + '\t1\n', 'OTHER\t1\n']:
            with self.subTest(row=row), self.assertRaises(ValueError):
                parse_tsv((HEADER + row).encode(), EARN_HEADER, {KEY})

    def test_wrong_header(self):
        with self.assertRaises(ValueError):
            parse_tsv(b'wrong\t2020\n', EARN_HEADER, {KEY})

    def test_context_and_cost_rejected(self):
        for country, currency, year, cost in [('PL','EUR',2020,'1'), ('NL','EUR',2021,'1'), ('DE','EUR',2020,'1'), ('PL','PLN',True,'1'), ('PL','PLN',2020,'-1'), ('PL','PLN',2020,'1e2'), ('PL','PLN',2020,1), ('PL','PLN',2020,'NaN')]:
            with self.subTest(country=country, currency=currency, year=year, cost=cost), self.assertRaises(ValueError):
                reference_worker('.', country=country, currency=currency, year=year, cost=cost)

    def test_digest_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / 'income_PL.tsv').write_bytes(b'tampered')
            with self.assertRaisesRegex(ValueError, 'digest mismatch'):
                reference_worker(directory, country='PL', currency='PLN', year=2020)

    @unittest.skipUnless(os.environ.get('LI006E_SOURCE_DIR'), 'Original TSV files not supplied')
    def test_actual_sources(self):
        directory = os.environ['LI006E_SOURCE_DIR']
        for country, currency, net, hours, rate, equivalent in [('PL','PLN','50545.14','2021','25.01','4.00'), ('NL','EUR','39142.87','2070','18.91','5.29')]:
            with self.subTest(country=country):
                result = reference_worker(directory, country=country, currency=currency, year=2020, cost='100')
                self.assertEqual((result['annual_modeled_net'], result['annual_proxy_paid_hours'], result['modeled_net_per_paid_hour'], result['equivalent_paid_hours']), (net,hours,rate,equivalent))
                self.assertFalse(result['production_eligible'])
                self.assertFalse(result['calculation_eligible'])
                self.assertFalse(result['population_matched'])
                self.assertEqual(reference_worker(directory, country=country, currency=currency, year=2020, cost='0')['equivalent_paid_hours'], '0.00')
                self.assertIsNone(reference_worker(directory, country=country, currency=currency, year=2020)['equivalent_paid_hours'])


if __name__ == '__main__':
    unittest.main()
