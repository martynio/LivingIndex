"""LI-006E: non-production reference-worker research model.

Source: Eurostat earn_nt_net (OECD compilation for 2020) and lc_nnum2_r2,
DOIs 10.2908/EARN_NT_NET and 10.2908/LC_NNUM2_R2. Operator exports received
2026-11-30; see docs/project/LI-006E-INCOME-PAID-TIME-RESEARCH.md.
Living Index derives ratios; Eurostat/OECD do not endorse the results.
"""
import csv
import hashlib
import io
import re
from decimal import Decimal, ROUND_HALF_UP, localcontext
from pathlib import Path

VERSION = 'reference-worker-01-pl-nl-2020-v1'
EARN_HEADER = r'freq,currency,estruct,ecase,geo\TIME_PERIOD'
HOURS_HEADER = r'freq,sizeclas,worktime,indic_lc,nace_r2,unit,geo\TIME_PERIOD'
SOURCES = {
    'income_PL.tsv': ('979e62a9fb0a9ce9cf7bc5e189ab92bb82a60815bc8c3bd3125cfca923cf0335', EARN_HEADER, {'A,NAC,NET,P1_NCH_AW100,PL'}),
    'income_NL.tsv': ('726e3da0754d71c38ed3f5943a5e26ad5833458d11f55a3764994acc3391cd68', EARN_HEADER, {'A,EUR,NET,P1_NCH_AW100,NL'}),
    'paid_hours_PL_NL.tsv': ('55bce0790bf4d8ef4d0c2090e69dae6e8bcee5c3a39d19e10002a0a332172afb', HOURS_HEADER, {'A,GE10,FT,HP_SAL_AVG,B-N,HR_SAL,PL', 'A,GE10,FT,HP_SAL_AVG,B-N,HR_SAL,NL'}),
}
NUMBER = re.compile(r'[0-9]{1,12}(?:\.[0-9]{1,6})?')
CURRENCIES = {'PL': 'PLN', 'NL': 'EUR'}


def number(value):
    if not isinstance(value, str) or not NUMBER.fullmatch(value):
        raise ValueError('Expected nonnegative bounded decimal string')
    return Decimal(value)


def parse_tsv(raw, header, coordinates):
    rows = list(csv.reader(io.StringIO(raw.decode('utf-8-sig')), delimiter='\t'))
    if not rows or [v.strip() for v in rows[0]] != [header, '2020']:
        raise ValueError('Unexpected TSV header')
    values = {}
    for row in rows[1:]:
        if len(row) != 2 or row[0] not in coordinates or row[0] in values:
            raise ValueError('Unexpected or duplicate coordinate')
        # Reject missing values and all nonempty flags, not just known flags.
        value = number(row[1].strip())
        if value <= 0:
            raise ValueError('Nonpositive source observation')
        values[row[0]] = value
    if set(values) != coordinates:
        raise ValueError('Missing observation')
    return values


def reference_worker(directory, *, country, currency, year, cost=None):
    """Use only the three pinned, separately reconciled source files.

    Cost is optional, hypothetical and in the stated 2020 national currency.
    Paid hours are a proxy population, not hours of the modeled wage earner.
    """
    if not isinstance(country, str) or country not in CURRENCIES or currency != CURRENCIES[country] or type(year) is not int or year != 2020:
        raise ValueError('Unsupported country/currency/year')
    price = None if cost is None else number(cost)
    all_values = {}
    for name, (digest, header, coordinates) in SOURCES.items():
        raw = (Path(directory) / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError('Source digest mismatch: ' + name)
        all_values.update(parse_tsv(raw, header, coordinates))
    net = all_values[f'A,{"NAC" if country == "PL" else "EUR"},NET,P1_NCH_AW100,{country}']
    hours = all_values[f'A,GE10,FT,HP_SAL_AVG,B-N,HR_SAL,{country}']
    with localcontext() as ctx:
        ctx.prec = 50
        def display(value):
            return format(value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP), 'f')
        return {'schema_version': '1.0.0', 'version_id': VERSION,
                'kind': 'source_backed_reference_scenario', 'production_eligible': False,
                'calculation_eligible': False, 'country': country, 'currency': currency,
                'year': year, 'earnings_case': 'P1_NCH_AW100',
                'annual_modeled_net': format(net, 'f'), 'annual_proxy_paid_hours': format(hours, 'f'),
                'modeled_net_per_paid_hour': display(net / hours),
                'hypothetical_cost': None if price is None else format(price, 'f'),
                'equivalent_paid_hours': None if price is None else display(price * hours / net),
                'population_matched': False, 'source_flags': {'earnings': None, 'hours': None},
                'sources': {'earnings': 'Eurostat earn_nt_net (OECD compilation for 2020)',
                            'hours': 'Eurostat lc_nnum2_r2 A/GE10/FT/HP_SAL_AVG/B-N/HR_SAL'},
                'source_sha256': {name: meta[0] for name, meta in SOURCES.items()},
                'provenance': 'TSV bytes pinned; JSON-stat pasted text reconciled; original JSON bytes unavailable',
                'limitations': ['Proxy denominator, not an observed hourly wage.',
                                'Different wage and hours populations; national overtime definitions may differ.',
                                'Paid hours include paid nonworking time; cost must be hypothetical 2020 local currency.',
                                'Research only; no production publication or commercial reuse clearance.']}
