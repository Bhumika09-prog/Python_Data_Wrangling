#!/usr/bin/env python
# coding: utf-8

# In[1]:


# queries.py
# All functions assume loader.load_dataset() shape:
# ds: dict[str_id] -> {age, workclass, fnlwgt, education, education_num, marital_status,
#                      occupation, relationship, race, sex, capital_gain, capital_loss,
#                      hours_per_week, native_country, income}

from statistics import stdev
from collections import Counter

def _to_int_safe(x, default=None):
    try:
        return int(x)
    except:
        return default

def missing_workclass(ds):
    """(i) Return list of record IDs with missing/unknown workclass."""
    return [rid for rid, r in ds.items() if r.get('workclass') in (None, '', '?')]

def std_capital(ds):
    """(ii) Standard deviation of capital_gain and capital_loss (ignores blanks/non-numeric)."""
    gains = [_to_int_safe(r.get('capital_gain'), 0) for r in ds.values()]
    losses = [_to_int_safe(r.get('capital_loss'), 0) for r in ds.values()]
    # stdev requires at least 2 values; handle edge cases
    gains = [g for g in gains if g is not None]
    losses = [l for l in losses if l is not None]
    return {
        'capital_gain_stdev': (stdev(gains) if len(gains) > 1 else 0.0),
        'capital_loss_stdev': (stdev(losses) if len(losses) > 1 else 0.0)
    }

def native_country_of(ds, rid):
    """(iii) Get native country for a given record ID."""
    return ds.get(str(rid), {}).get('native_country')

def count_by_country(ds, country):
    """(iv) Total number of people from a given native country (case-sensitive to dataset)."""
    return sum(1 for r in ds.values() if r.get('native_country') == country)

def count_doctorates(ds):
    """(v) Total number of people with Doctorate degree."""
    # Adult dataset uses 'Doctorate' in 'education'
    return sum(1 for r in ds.values() if r.get('education') == 'Doctorate')

def occupation_of(ds, rid):
    """(vi) Occupation for a given record ID."""
    return ds.get(str(rid), {}).get('occupation')

def marital_status_stats(ds):
    """(vii) Basic statistics (counts & percentages) for marital_status."""
    counts = Counter(r.get('marital_status') for r in ds.values())
    total = sum(counts.values()) or 1
    pct = {k: round(v * 100.0 / total, 2) for k, v in counts.items()}
    return {'counts': dict(counts), 'percentages': pct, 'total': total}

def race_stats(ds):
    """(viii) Basic statistics (counts & percentages) for race."""
    counts = Counter(r.get('race') for r in ds.values())
    total = sum(counts.values()) or 1
    pct = {k: round(v * 100.0 / total, 2) for k, v in counts.items()}
    return {'counts': dict(counts), 'percentages': pct, 'total': total}

def average_age_income_gt_50k(ds):
    """(ix) Average age of people whose income is >50K."""
    ages = [_to_int_safe(r.get('age')) for r in ds.values() if r.get('income') == '>50K']
    ages = [a for a in ages if a is not None]
    if not ages:
        return 0.0
    return round(sum(ages) / len(ages), 2)

def occupations_income_le_50k(ds):
    """(x) List/Counts of occupations for those with income <=50K."""
    occ = [r.get('occupation') for r in ds.values() if r.get('income') == '<=50K']
    counts = Counter(occ)
    return {'counts': dict(counts), 'unique_occupations': sorted(set(occ))}

def income_pct_by_gender(ds):
    """(xi) Percentage of people per gender with >50K and <=50K."""
    # Map counts by gender
    totals = {}
    for r in ds.values():
        g = r.get('sex')  # Adult dataset uses 'sex'
        inc = r.get('income')
        if not g or inc not in ('>50K','<=50K'):
            continue
        totals.setdefault(g, {'>50K': 0, '<=50K': 0})
        totals[g][inc] += 1
    # Convert to percentages
    result = {}
    for g, d in totals.items():
        t = d['>50K'] + d['<=50K'] or 1
        result[g] = {
            '>50K_pct': round(d['>50K'] * 100.0 / t, 2),
            '<=50K_pct': round(d['<=50K'] * 100.0 / t, 2),
            'total': t
        }
    return result

def avg_income_never_married(ds):
    """(xii) 'Average income' for 'Never-married' doesn’t exist numerically in Adult dataset.
    We return the proportion earning >50K among Never-married as a proxy.
    """
    subset = [r for r in ds.values() if r.get('marital_status') == 'Never-married']
    if not subset:
        return {'never_married_count': 0, 'pct_gt_50K': 0.0}
    gt = sum(1 for r in subset if r.get('income') == '>50K')
    pct = round(gt * 100.0 / len(subset), 2)
    return {'never_married_count': len(subset), 'pct_gt_50K': pct}

def demographics_income_gt_50k(ds):
    """(xiii) Return list of (age, race, sex) for income >50K."""
    out = []
    for r in ds.values():
        if r.get('income') == '>50K':
            out.append((_to_int_safe(r.get('age')), r.get('race'), r.get('sex')))
    return out

def demographics_income_le_50k(ds):
    """(xiv) Return list of (age, race, sex) for income <=50K."""
    out = []
    for r in ds.values():
        if r.get('income') == '<=50K':
            out.append((_to_int_safe(r.get('age')), r.get('race'), r.get('sex')))
    return out

def income_gender_race_doctorate(ds):
    """(xv) Return list of (income, sex, race) for anyone with Doctorate."""
    out = []
    for r in ds.values():
        if r.get('education') == 'Doctorate':
            out.append((r.get('income'), r.get('sex'), r.get('race')))
    return out

