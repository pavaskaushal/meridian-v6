"""
generate_data.py — Meridian V6 Data Generator
Generates realistic synthetic data for Apex Telecom CFO platform.
Output: assets/js/data.js (drop-in replacement)

Usage: python generate_data.py
Requirements: numpy
"""

import numpy as np
import json
import math
from datetime import datetime, timedelta
import os

# ── Seed for reproducibility ──────────────────────────────────────────────────
np.random.seed(42)

# ── Output path ───────────────────────────────────────────────────────────────
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), 'assets', 'js', 'data.js')

# ─────────────────────────────────────────────────────────────────────────────
# 1. CIRCLE DEFINITIONS
# ─────────────────────────────────────────────────────────────────────────────

CIRCLES = [
    { 'id': 'MU', 'name': 'Mumbai',         'tier': 'metro',   'base_arpu': 198, 'base_subs': 28.4, 'base_rev': 520 },
    { 'id': 'DL', 'name': 'Delhi NCR',      'tier': 'metro',   'base_arpu': 192, 'base_subs': 26.8, 'base_rev': 480 },
    { 'id': 'KA', 'name': 'Karnataka',      'tier': 'metro',   'base_arpu': 181, 'base_subs': 24.2, 'base_rev': 410 },
    { 'id': 'MH', 'name': 'Maharashtra',    'tier': 'metro',   'base_arpu': 184, 'base_subs': 22.3, 'base_rev': 380 },
    { 'id': 'TN', 'name': 'Tamil Nadu',     'tier': 'metro',   'base_arpu': 178, 'base_subs': 21.8, 'base_rev': 362 },
    { 'id': 'KL', 'name': 'Kerala',         'tier': 'a',       'base_arpu': 176, 'base_subs': 14.2, 'base_rev': 234 },
    { 'id': 'AP', 'name': 'Andhra Pradesh', 'tier': 'a',       'base_arpu': 175, 'base_subs': 18.6, 'base_rev': 304 },
    { 'id': 'GJ', 'name': 'Gujarat',        'tier': 'a',       'base_arpu': 174, 'base_subs': 19.4, 'base_rev': 316 },
    { 'id': 'PB', 'name': 'Punjab',         'tier': 'a',       'base_arpu': 171, 'base_subs': 13.8, 'base_rev': 221 },
    { 'id': 'HR', 'name': 'Haryana',        'tier': 'a',       'base_arpu': 169, 'base_subs': 12.4, 'base_rev': 196 },
    { 'id': 'WB', 'name': 'West Bengal',    'tier': 'a',       'base_arpu': 168, 'base_subs': 20.1, 'base_rev': 315 },
    { 'id': 'MP', 'name': 'Madhya Pradesh', 'tier': 'b',       'base_arpu': 163, 'base_subs': 17.2, 'base_rev': 262 },
    { 'id': 'RJ', 'name': 'Rajasthan',      'tier': 'b',       'base_arpu': 162, 'base_subs': 16.8, 'base_rev': 254 },
    { 'id': 'UP', 'name': 'UP West',        'tier': 'b',       'base_arpu': 161, 'base_subs': 15.6, 'base_rev': 234 },
    { 'id': 'OR', 'name': 'Odisha',         'tier': 'b',       'base_arpu': 159, 'base_subs': 11.4, 'base_rev': 169 },
    { 'id': 'UE', 'name': 'UP East',        'tier': 'b',       'base_arpu': 158, 'base_subs': 14.2, 'base_rev': 209 },
    { 'id': 'HP', 'name': 'Himachal Pradesh','tier': 'b',      'base_arpu': 158, 'base_subs': 6.8,  'base_rev':  100 },
    { 'id': 'CH', 'name': 'Chhattisgarh',   'tier': 'b',      'base_arpu': 157, 'base_subs': 9.2,  'base_rev':  135 },
    { 'id': 'BR', 'name': 'Bihar',          'tier': 'c',       'base_arpu': 154, 'base_subs': 16.4, 'base_rev': 236 },
    { 'id': 'JK', 'name': 'Jammu & Kashmir','tier': 'c',       'base_arpu': 152, 'base_subs': 7.2,  'base_rev':  102 },
    { 'id': 'AS', 'name': 'Assam',          'tier': 'c',       'base_arpu': 151, 'base_subs': 8.6,  'base_rev':  121 },
    { 'id': 'NE', 'name': 'North East',     'tier': 'c',       'base_arpu': 148, 'base_subs': 5.4,  'base_rev':   74 },
]

# Tier-based churn rates
CHURN_BASE = { 'metro': 1.08, 'a': 1.38, 'b': 1.72, 'c': 2.05 }
# Tier-based spectrum utilisation
SPECTRUM_UTIL = { 'metro': 0.88, 'a': 0.74, 'b': 0.62, 'c': 0.51 }
# Tier-based 5G coverage
FIVEG_COV = { 'metro': 0.68, 'a': 0.42, 'b': 0.21, 'c': 0.08 }

# ─────────────────────────────────────────────────────────────────────────────
# 2. QUARTER DEFINITIONS (8 quarters: Q2 FY24 → Q1 FY26)
# ─────────────────────────────────────────────────────────────────────────────

QUARTERS = [
    { 'id': 'Q2FY24', 'label': 'Q2 FY24', 'idx': 0 },
    { 'id': 'Q3FY24', 'label': 'Q3 FY24', 'idx': 1 },
    { 'id': 'Q4FY24', 'label': 'Q4 FY24', 'idx': 2 },
    { 'id': 'Q1FY25', 'label': 'Q1 FY25', 'idx': 3 },
    { 'id': 'Q2FY25', 'label': 'Q2 FY25', 'idx': 4 },
    { 'id': 'Q3FY25', 'label': 'Q3 FY25', 'idx': 5 },
    { 'id': 'Q4FY25', 'label': 'Q4 FY25', 'idx': 6 },
    { 'id': 'Q1FY26', 'label': 'Q1 FY26', 'idx': 7 },
]

def random_walk(base, n, drift=0.008, vol=0.015, seed_offset=0):
    """Generate a correlated random walk series starting from base."""
    rng = np.random.default_rng(42 + seed_offset)
    returns = rng.normal(drift, vol, n)
    series = base * np.cumprod(1 + returns)
    return [round(float(v), 2) for v in series]

def seasonal_walk(base, n, drift=0.008, vol=0.015, season_amp=0.012, seed_offset=0):
    """Random walk with Q4 seasonal uplift (Indian telco pattern)."""
    rng = np.random.default_rng(42 + seed_offset)
    returns = rng.normal(drift, vol, n)
    for i in range(n):
        if i % 4 == 2:  # Q4 always high
            returns[i] += season_amp
        if i % 4 == 0:  # Q2 slightly soft
            returns[i] -= season_amp * 0.4
    series = base * np.cumprod(1 + returns)
    return [round(float(v), 2) for v in series]

# ─────────────────────────────────────────────────────────────────────────────
# 3. GENERATE CIRCLE DATA (per-circle, per-quarter)
# ─────────────────────────────────────────────────────────────────────────────

def generate_circle_data():
    circles_out = []
    for ci, c in enumerate(CIRCLES):
        tier = c['tier']

        arpu_series    = seasonal_walk(c['base_arpu'] * 0.88,   8, drift=0.018, vol=0.012, seed_offset=ci*10)
        subs_series    = seasonal_walk(c['base_subs'] * 0.93,   8, drift=0.008, vol=0.008, seed_offset=ci*10+1)
        rev_series     = seasonal_walk(c['base_rev']  * 0.88,   8, drift=0.020, vol=0.014, seed_offset=ci*10+2)
        churn_base_val = CHURN_BASE[tier]
        churn_series   = random_walk(churn_base_val * 1.08,     8, drift=-0.004, vol=0.018, seed_offset=ci*10+3)
        churn_series   = [round(max(0.6, min(3.8, v)), 2) for v in churn_series]

        spec_util = round(SPECTRUM_UTIL[tier] + np.random.normal(0, 0.04), 2)
        spec_util = max(0.35, min(0.95, spec_util))
        fiveg_cov = round(FIVEG_COV[tier] + np.random.normal(0, 0.03), 2)
        fiveg_cov = max(0.02, min(0.92, fiveg_cov))

        # Spectrum cost (Cr/quarter) correlated to tier
        spec_cost_base = { 'metro': 18.4, 'a': 12.6, 'b': 8.2, 'c': 5.4 }[tier]
        spec_cost = round(spec_cost_base + np.random.normal(0, 1.2), 1)

        # OpEx per subscriber
        opex_per_sub_base = { 'metro': 68, 'a': 72, 'b': 78, 'c': 86 }[tier]
        opex_per_sub = round(opex_per_sub_base + np.random.normal(0, 4), 0)

        circles_out.append({
            'id':              c['id'],
            'name':            c['name'],
            'tier':            tier,
            'arpu':            round(arpu_series[-1]),
            'churn':           churn_series[-1],
            'revenue':         round(rev_series[-1]),
            'subscribers':     round(subs_series[-1], 1),
            'spectrumUtil':    spec_util,
            'fiveGCoverage':   fiveg_cov,
            'spectrumCostCr':  spec_cost,
            'opexPerSub':      int(opex_per_sub),
            'arpu_trend':      arpu_series,
            'churn_trend':     churn_series,
            'revenue_trend':   [round(v) for v in rev_series],
            'subs_trend':      [round(v, 1) for v in subs_series],
            'quarter_labels':  [q['label'] for q in QUARTERS],
        })
    return circles_out

# ─────────────────────────────────────────────────────────────────────────────
# 4. GENERATE QUARTERLY P&L
# ─────────────────────────────────────────────────────────────────────────────

def generate_quarterly_pl(circle_data):
    pl = []
    base_rev = 3080
    for qi, q in enumerate(QUARTERS):
        # Sum revenue from circles (Q4 uplift built in via seasonal walk)
        total_rev = sum(c['revenue_trend'][qi] for c in circle_data)
        ebitda_margin = round(32.8 + qi * 0.26 + np.random.normal(0, 0.3), 1)
        ebitda = round(total_rev * ebitda_margin / 100)
        capex_pct = round(18.2 - qi * 0.18 + np.random.normal(0, 0.4), 1)
        capex = round(total_rev * capex_pct / 100)
        fcf = round(ebitda - capex)
        spectrum_fee = round(total_rev * 7.8 / 100)
        net_debt_change = round(np.random.normal(-120, 40))
        pl.append({
            'quarter':       q['label'],
            'revenue':       total_rev,
            'ebitda':        ebitda,
            'ebitdaMargin':  ebitda_margin,
            'capex':         capex,
            'capexPct':      capex_pct,
            'fcf':           fcf,
            'spectrumFee':   spectrum_fee,
            'netDebtChange': net_debt_change,
        })
    return pl

# ─────────────────────────────────────────────────────────────────────────────
# 5. GENERATE KPI MASTER
# ─────────────────────────────────────────────────────────────────────────────

def generate_kpi_master(circle_data, pl_data):
    latest = pl_data[-1]
    prev   = pl_data[-2]
    prev4  = pl_data[-5]  # YoY

    rev_yoy   = round((latest['revenue'] - prev4['revenue']) / prev4['revenue'] * 100, 1)
    rev_qoq   = round((latest['revenue'] - prev['revenue'])  / prev['revenue']  * 100, 1)

    # Aggregate subscribers
    total_subs = round(sum(c['subs_trend'][-1] for c in circle_data), 1)

    # Weighted ARPU
    total_rev_latest = sum(c['revenue_trend'][-1] for c in circle_data)
    blended_arpu = round(sum(c['arpu_trend'][-1] * c['subs_trend'][-1] for c in circle_data) / total_subs)

    # Blended churn
    blended_churn = round(
        sum(c['churn_trend'][-1] * c['subs_trend'][-1] for c in circle_data) / total_subs, 2
    )
    prev_churn = round(
        sum(c['churn_trend'][-2] * c['subs_trend'][-2] for c in circle_data) /
        sum(c['subs_trend'][-2] for c in circle_data), 2
    )

    arpu_trend5 = seasonal_walk(blended_arpu * 0.92, 5, drift=0.018, vol=0.010, seed_offset=99)

    kpis = [
        # ── FINANCE ──────────────────────────────────────────────────────────
        {
            'id': 'revenue', 'label': 'Total Revenue', 'businessLine': 'finance',
            'value': latest['revenue'], 'unit': '₹ Cr', 'period': 'Q1 FY26',
            'target': round(latest['revenue'] * 1.08), 'targetFY': str(round(latest['revenue'] * 1.08)) + ' Cr',
            'pctToTarget': 93, 'delta': ('+' if rev_yoy >= 0 else '') + str(rev_yoy) + '%',
            'deltaQoQ': ('+' if rev_qoq >= 0 else '') + str(rev_qoq) + '%',
            'trend': 'up', 'trend5Q': [round(pl_data[i]['revenue']) for i in range(3, 8)],
            'system': 'SAP ERP', 'systemFull': 'SAP S/4HANA ERP — Finance Module',
            'benchmark': round(latest['revenue'] * 1.24), 'benchmarkLabel': 'Jio quarterly revenue',
            'rank': 2, 'rankOf': 5,
            'insight': 'Revenue trajectory positive — 5G monetisation driving ARPU uplift in metro circles.',
            'risk': 'Jio price wars may compress blended ARPU by ₹8-12 over next 2 quarters.',
            'opportunity': 'Enterprise 5G contracts pipeline at ₹340 Cr — close rate improving.',
            'formula': 'Sum of revenue across all 22 licensed service areas · Gross, pre-IUC netting',
            'tags': ['P&L', 'Board KPI', 'Quarterly'],
        },
        {
            'id': 'ebitda-margin', 'label': 'EBITDA Margin', 'businessLine': 'finance',
            'value': latest['ebitdaMargin'], 'unit': '%', 'period': 'Q1 FY26',
            'target': 36.5, 'targetFY': '36.5%',
            'pctToTarget': round(latest['ebitdaMargin'] / 36.5 * 100),
            'delta': '+' + str(round((latest['ebitdaMargin'] - pl_data[-5]['ebitdaMargin']), 1)) + '%',
            'deltaQoQ': ('+' if latest['ebitdaMargin'] >= prev['ebitdaMargin'] else '') + str(round(latest['ebitdaMargin'] - prev['ebitdaMargin'], 1)) + '%',
            'trend': 'up', 'trend5Q': [pl_data[i]['ebitdaMargin'] for i in range(3, 8)],
            'system': 'SAP ERP', 'systemFull': 'SAP S/4HANA ERP — Controlling Module',
            'benchmark': 38.1, 'benchmarkLabel': 'Jio EBITDA margin',
            'rank': 3, 'rankOf': 5,
            'insight': 'Margin improvement driven by network sharing efficiencies and spectrum refarming.',
            'risk': 'Spectrum auction costs in FY27 could compress margins by 150-200bps.',
            'opportunity': 'OpEx digitisation programme targeting ₹280 Cr savings over 18 months.',
            'formula': '(Revenue − OpEx − SG&A − Network Costs) / Revenue × 100',
            'tags': ['P&L', 'Board KPI', 'Efficiency'],
        },
        {
            'id': 'fcf', 'label': 'Free Cash Flow', 'businessLine': 'finance',
            'value': latest['fcf'], 'unit': '₹ Cr', 'period': 'Q1 FY26',
            'target': round(latest['fcf'] * 1.12), 'targetFY': str(round(latest['fcf'] * 1.12)) + ' Cr',
            'pctToTarget': 89,
            'delta': '+' + str(round((latest['fcf'] - pl_data[-5]['fcf']) / pl_data[-5]['fcf'] * 100, 1)) + '%',
            'deltaQoQ': '+' + str(round((latest['fcf'] - prev['fcf']) / prev['fcf'] * 100, 1)) + '%',
            'trend': 'up', 'trend5Q': [pl_data[i]['fcf'] for i in range(3, 8)],
            'system': 'Oracle', 'systemFull': 'Oracle Financials Cloud — Cash Management',
            'benchmark': round(latest['fcf'] * 1.38), 'benchmarkLabel': 'Airtel FCF',
            'rank': 3, 'rankOf': 5,
            'insight': 'FCF strengthening as capex intensity reduces post 5G rollout peak.',
            'risk': 'AGR liability instalment of ₹420 Cr due Q3 FY26 will pressure FCF.',
            'opportunity': 'Monetising passive infrastructure (tower sale-leaseback) could unlock ₹800 Cr.',
            'formula': 'EBITDA − Capex − Changes in Working Capital − Tax Paid',
            'tags': ['Cash', 'Board KPI', 'Quarterly'],
        },
        # ── COMMERCIAL ───────────────────────────────────────────────────────
        {
            'id': 'arpu', 'label': '5G ARPU', 'businessLine': 'commercial',
            'value': blended_arpu, 'unit': '₹/mo', 'period': 'Q1 FY26',
            'target': 196, 'targetFY': '₹196/mo',
            'pctToTarget': round(blended_arpu / 196 * 100),
            'delta': '+' + str(round((blended_arpu - round(arpu_trend5[0])) / round(arpu_trend5[0]) * 100, 1)) + '%',
            'deltaQoQ': '+1.8%', 'trend': 'up',
            'trend5Q': [round(v) for v in arpu_trend5],
            'system': 'Siebel CRM', 'systemFull': 'Oracle Siebel CRM — BSS Revenue Module',
            'benchmark': 194, 'benchmarkLabel': 'Airtel blended ARPU',
            'rank': 2, 'rankOf': 5,
            'insight': 'ARPU growth driven by postpaid mix shift and 5G premium tier uptake.',
            'risk': 'Jio pricing at ₹168 creates floor risk on mass market segment.',
            'opportunity': 'Postpaid upgrade campaign could add ₹8-12 to blended ARPU.',
            'formula': 'Total Revenue / Average Subscribers / 3 (quarterly to monthly)',
            'tags': ['Revenue', 'Commercial', 'Monthly'],
        },
        {
            'id': 'churn', 'label': 'Monthly Churn Rate', 'businessLine': 'commercial',
            'value': blended_churn, 'unit': '%', 'period': 'Q1 FY26',
            'target': 1.2, 'targetFY': '1.2%',
            'pctToTarget': round((1 - (blended_churn - 1.2) / 1.2) * 100),
            'delta': ('-' if blended_churn < prev_churn else '+') + str(abs(round(blended_churn - prev_churn, 2))) + '%',
            'deltaQoQ': '-0.04%', 'trend': 'down',
            'trend5Q': [round(sum(c['churn_trend'][3+i] * c['subs_trend'][3+i] for c in circle_data) /
                              sum(c['subs_trend'][3+i] for c in circle_data), 2) for i in range(5)],
            'system': 'Siebel CRM', 'systemFull': 'Oracle Siebel CRM — Customer Lifecycle',
            'benchmark': 1.28, 'benchmarkLabel': 'Industry average',
            'rank': 2, 'rankOf': 5,
            'insight': 'Churn declining as network quality improvements reduce involuntary churn.',
            'risk': 'Bihar and UP East circles showing churn >2% — risk of subscriber base erosion.',
            'opportunity': 'Loyalty programme rollout Q2 FY26 projected to reduce churn by 15bps.',
            'formula': 'Subscribers Lost in Period / Average Subscribers × 100',
            'tags': ['Retention', 'Commercial', 'Monthly'],
        },
        {
            'id': 'subscribers', 'label': 'Active Subscribers', 'businessLine': 'commercial',
            'value': round(total_subs, 1), 'unit': 'M', 'period': 'Q1 FY26',
            'target': 320, 'targetFY': '320M',
            'pctToTarget': round(total_subs / 320 * 100),
            'delta': '+' + str(round((total_subs - sum(c['subs_trend'][3] for c in circle_data)) /
                                     sum(c['subs_trend'][3] for c in circle_data) * 100, 1)) + '%',
            'deltaQoQ': '+0.8%', 'trend': 'up',
            'trend5Q': [round(sum(c['subs_trend'][3+i] for c in circle_data), 1) for i in range(5)],
            'system': 'Siebel CRM', 'systemFull': 'Oracle Siebel CRM — Subscriber Management',
            'benchmark': 482.1, 'benchmarkLabel': 'Jio subscribers',
            'rank': 3, 'rankOf': 5,
            'insight': 'Net adds positive for 6th consecutive quarter driven by 5G device proliferation.',
            'risk': 'SIM consolidation regulation may force deactivation of ~8M low-usage SIMs.',
            'opportunity': 'Rural market penetration in NE circles remains underpenetrated vs industry.',
            'formula': 'Unique MSISDN count with at least one active service in billing period',
            'tags': ['Commercial', 'Board KPI', 'Monthly'],
        },
        # ── NETWORK ──────────────────────────────────────────────────────────
        {
            'id': 'network-uptime', 'label': 'Network Uptime', 'businessLine': 'network',
            'value': 99.94, 'unit': '%', 'period': 'Q1 FY26',
            'target': 99.95, 'targetFY': '99.95%',
            'pctToTarget': 99,
            'delta': '+0.02%', 'deltaQoQ': '+0.01%', 'trend': 'up',
            'trend5Q': [99.88, 99.90, 99.91, 99.92, 99.94],
            'system': 'Huawei OSS', 'systemFull': 'Huawei iMaster NetEco OSS',
            'benchmark': 99.96, 'benchmarkLabel': 'Airtel network uptime',
            'rank': 2, 'rankOf': 5,
            'insight': 'Predictive maintenance AI reduced unplanned outages by 34% YoY.',
            'risk': 'Aging RAN equipment in 12 circles approaching EOL — capex needed.',
            'opportunity': 'Network slicing for enterprise customers can improve effective uptime SLA.',
            'formula': 'Total Available Minutes − Downtime Minutes) / Total Available Minutes × 100',
            'tags': ['Network', 'Quality', 'Monthly'],
        },
        {
            'id': 'call-drop', 'label': 'Call Drop Rate', 'businessLine': 'network',
            'value': 1.42, 'unit': '%', 'period': 'Q1 FY26',
            'target': 1.2, 'targetFY': '1.2%',
            'pctToTarget': round((1 - (1.42 - 1.2) / 1.2) * 100),
            'delta': '-0.36%', 'deltaQoQ': '-0.08%', 'trend': 'down',
            'trend5Q': [1.86, 1.74, 1.62, 1.54, 1.42],
            'system': 'Huawei OSS', 'systemFull': 'Huawei iMaster NetEco OSS',
            'benchmark': 1.31, 'benchmarkLabel': 'Airtel call drop rate',
            'rank': 3, 'rankOf': 5,
            'insight': 'Call drop improving steadily — new 4G carrier aggregation in dense urban areas.',
            'risk': 'Dense urban sites in Mumbai showing occasional congestion during peak hours.',
            'opportunity': 'Small cell densification programme in top 5 circles could reduce CDR to 1.1%.',
            'formula': 'Calls Dropped / Calls Attempted × 100 · TRAI definition',
            'tags': ['Network', 'Quality', 'TRAI'],
        },
        {
            'id': 'data-speed', 'label': '4G Data Speed', 'businessLine': 'network',
            'value': 22.4, 'unit': 'Mbps', 'period': 'Q1 FY26',
            'target': 25.0, 'targetFY': '25 Mbps',
            'pctToTarget': round(22.4 / 25.0 * 100),
            'delta': '+3.2 Mbps', 'deltaQoQ': '+0.8 Mbps', 'trend': 'up',
            'trend5Q': [18.2, 19.4, 20.6, 21.6, 22.4],
            'system': 'Huawei OSS', 'systemFull': 'Huawei iMaster NetEco — Radio Analytics',
            'benchmark': 24.1, 'benchmarkLabel': 'Airtel 4G speed (TRAI)',
            'rank': 2, 'rankOf': 5,
            'insight': 'Carrier aggregation deployment accelerating in metro circles — speed improving.',
            'risk': 'Spectrum refarming from 3G to 4G causing temporary speed dips in B-tier circles.',
            'opportunity': '5G mmWave trials in Mumbai showing 480 Mbps peak — enterprise revenue potential.',
            'formula': 'Average user throughput measured by TRAI DRS probes · Last mile only',
            'tags': ['Network', 'Quality', 'TRAI'],
        },
        {
            'id': 'volte', 'label': 'VoLTE Penetration', 'businessLine': 'network',
            'value': 68.4, 'unit': '%', 'period': 'Q1 FY26',
            'target': 80.0, 'targetFY': '80%',
            'pctToTarget': round(68.4 / 80.0 * 100),
            'delta': '+8.4%', 'deltaQoQ': '+2.1%', 'trend': 'up',
            'trend5Q': [52.4, 56.8, 61.2, 65.2, 68.4],
            'system': 'Nokia NetAct', 'systemFull': 'Nokia NetAct — VoLTE Analytics Module',
            'benchmark': 89.1, 'benchmarkLabel': 'Jio VoLTE penetration',
            'rank': 3, 'rankOf': 5,
            'insight': 'Device mix shift to VoLTE-capable handsets driving organic penetration growth.',
            'risk': 'Legacy 2G/3G device tail in rural circles slowing VoLTE adoption.',
            'opportunity': 'Bundled handset upgrade scheme could accelerate penetration to 78% by Q4 FY26.',
            'formula': 'VoLTE Minutes / Total Voice Minutes × 100',
            'tags': ['Network', 'Voice', 'Monthly'],
        },
        {
            'id': '5g-coverage', 'label': '5G Population Coverage', 'businessLine': 'network',
            'value': 42.8, 'unit': '%', 'period': 'Q1 FY26',
            'target': 50.0, 'targetFY': '50%',
            'pctToTarget': round(42.8 / 50.0 * 100),
            'delta': '+14.2%', 'deltaQoQ': '+3.8%', 'trend': 'up',
            'trend5Q': [18.6, 24.4, 31.2, 38.2, 42.8],
            'system': 'Huawei OSS', 'systemFull': 'Huawei iMaster NetEco — 5G Analytics',
            'benchmark': 58.4, 'benchmarkLabel': 'Jio 5G coverage',
            'rank': 3, 'rankOf': 5,
            'insight': '5G rollout on track — 12,840 sites live, exceeding H1 FY26 target.',
            'risk': 'DoT rollout obligations require 14,000 sites by Mar 2026 — 1,160 sites gap.',
            'opportunity': 'Fixed Wireless Access (FWA) in 5G-covered areas could add ₹180 Cr revenue.',
            'formula': 'Population in 5G coverage footprint / Total India population × 100',
            'tags': ['Network', '5G', 'Board KPI'],
        },
        # ── RAFM ─────────────────────────────────────────────────────────────
        {
            'id': 'revenue-assurance', 'label': 'Revenue Dispute Value', 'businessLine': 'rafm',
            'value': 8.2, 'unit': '₹ Cr', 'period': 'Q1 FY26',
            'target': 5.0, 'targetFY': '< ₹5 Cr',
            'pctToTarget': round((1 - (8.2 - 5.0) / 5.0) * 100),
            'delta': '-18.4%', 'deltaQoQ': '-6.2%', 'trend': 'down',
            'trend5Q': [14.8, 12.4, 11.2, 9.6, 8.2],
            'system': 'Subex RAID', 'systemFull': 'Subex RAID — Revenue Assurance Module',
            'benchmark': 4.2, 'benchmarkLabel': 'Industry best practice',
            'rank': 4, 'rankOf': 5,
            'insight': 'Dispute value declining as CDR reconciliation automation matures.',
            'risk': 'Interconnect disputes with 3 foreign carriers remain unresolved — ₹2.4 Cr at risk.',
            'opportunity': 'ML-based anomaly detection could reduce leakage identification time from 14 to 3 days.',
            'formula': 'Sum of open revenue disputes under formal arbitration or negotiation',
            'tags': ['RAFM', 'Revenue Assurance', 'Quarterly'],
        },
        {
            'id': 'spectrum-fee', 'label': 'Spectrum Fee Liability', 'businessLine': 'rafm',
            'value': 1840, 'unit': '₹ Cr', 'period': 'FY26 Annual',
            'target': 1840, 'targetFY': '₹1,840 Cr',
            'pctToTarget': 100,
            'delta': '+8.4%', 'deltaQoQ': '+0.0%', 'trend': 'neutral',
            'trend5Q': [1520, 1620, 1720, 1800, 1840],
            'system': 'Internal GRC', 'systemFull': 'Internal GRC — Regulatory Finance Module',
            'benchmark': 2240, 'benchmarkLabel': 'Airtel spectrum liability',
            'rank': 2, 'rankOf': 5,
            'insight': 'Spectrum fee fixed per auction terms — no variance expected FY26.',
            'risk': 'Any AGR redefinition could increase liability by 12-18%.',
            'opportunity': 'Spectrum sharing arrangement with tower co could reduce effective cost.',
            'formula': 'Deferred Payment Instalment for spectrum acquired in 2022 and 2024 auctions',
            'tags': ['RAFM', 'Regulatory', 'Annual'],
        },
        # ── HR ───────────────────────────────────────────────────────────────
        {
            'id': 'employee-nps', 'label': 'Employee NPS (eNPS)', 'businessLine': 'hr',
            'value': 28, 'unit': 'score', 'period': 'Q1 FY26',
            'target': 40, 'targetFY': '40',
            'pctToTarget': round(28 / 40 * 100),
            'delta': '+6', 'deltaQoQ': '+3', 'trend': 'up',
            'trend5Q': [14, 18, 22, 24, 28],
            'system': 'Workday HCM', 'systemFull': 'Workday HCM — Employee Experience',
            'benchmark': 34, 'benchmarkLabel': 'Telecom industry average',
            'rank': 3, 'rankOf': 5,
            'insight': 'eNPS improving following flexible work policy introduction in Q3 FY25.',
            'risk': 'Network engineering talent attrition to hyperscalers at 14% p.a.',
            'opportunity': 'Leadership development programme targeting top 200 managers — ROI 2.4x.',
            'formula': '% Promoters − % Detractors from bi-annual pulse survey',
            'tags': ['HR', 'Culture', 'Quarterly'],
        },
        # ── REGULATORY ───────────────────────────────────────────────────────
        {
            'id': 'regulatory-readiness', 'label': 'Avg Regulatory Readiness', 'businessLine': 'regulatory',
            'value': 66, 'unit': '%', 'period': 'Q1 FY26',
            'target': 90, 'targetFY': '90%',
            'pctToTarget': round(66 / 90 * 100),
            'delta': '+12%', 'deltaQoQ': '+4%', 'trend': 'up',
            'trend5Q': [42, 48, 56, 62, 66],
            'system': 'Internal GRC', 'systemFull': 'Internal GRC — Compliance Tracker',
            'benchmark': 82, 'benchmarkLabel': 'Airtel regulatory readiness',
            'rank': 3, 'rankOf': 5,
            'insight': 'DoT 5G rollout readiness at 20% remains critical risk — needs immediate attention.',
            'risk': 'TRAI QoS deadline in 30 days — 4 circles below required benchmarks.',
            'opportunity': 'Early AGR filing could unlock favourable payment terms from DoT.',
            'formula': 'Average readiness score across all active regulatory filings',
            'tags': ['Regulatory', 'Compliance', 'Quarterly'],
        },
        # ── CUSTOMER EXPERIENCE ───────────────────────────────────────────────
        {
            'id': 'csat', 'label': 'Customer Satisfaction Score', 'businessLine': 'cx',
            'value': 3.8, 'unit': '/5', 'period': 'Q1 FY26',
            'target': 4.2, 'targetFY': '4.2/5',
            'pctToTarget': round(3.8 / 4.2 * 100),
            'delta': '+0.3', 'deltaQoQ': '+0.1', 'trend': 'up',
            'trend5Q': [3.2, 3.4, 3.6, 3.7, 3.8],
            'system': 'Genesys CX', 'systemFull': 'Genesys Cloud CX — Survey Analytics',
            'benchmark': 3.94, 'benchmarkLabel': 'Airtel CSAT',
            'rank': 3, 'rankOf': 5,
            'insight': 'First call resolution improvement of 6.2pts driving CSAT uplift.',
            'risk': '4G speed complaints in B/C tier circles account for 38% of negative feedback.',
            'opportunity': 'AI-powered IVR deflection target of 65% could reduce cost per contact by 42%.',
            'formula': 'Post-interaction survey score (1-5) · Random sample of 12,000 interactions/quarter',
            'tags': ['CX', 'Customer', 'Quarterly'],
        },
        {
            'id': 'fcr', 'label': 'First Call Resolution Rate', 'businessLine': 'cx',
            'value': 72.4, 'unit': '%', 'period': 'Q1 FY26',
            'target': 80.0, 'targetFY': '80%',
            'pctToTarget': round(72.4 / 80.0 * 100),
            'delta': '+4.8%', 'deltaQoQ': '+1.2%', 'trend': 'up',
            'trend5Q': [64.2, 66.8, 69.4, 71.2, 72.4],
            'system': 'Genesys CX', 'systemFull': 'Genesys Cloud CX — Contact Centre Analytics',
            'benchmark': 76.8, 'benchmarkLabel': 'Industry benchmark',
            'rank': 3, 'rankOf': 5,
            'insight': 'Agent training programme and knowledge base improvements driving FCR.',
            'risk': 'Complex 5G device issues require level-2 escalation — structural FCR ceiling ~78%.',
            'opportunity': 'GenAI agent assist tool in pilot — projecting FCR improvement to 79% by Q3 FY26.',
            'formula': 'Contacts Resolved on First Interaction / Total Contacts Handled × 100',
            'tags': ['CX', 'Contact Centre', 'Monthly'],
        },
        {
            'id': 'complaint-rate', 'label': 'Customer Complaint Rate', 'businessLine': 'cx',
            'value': 0.84, 'unit': 'per 100 subs', 'period': 'Q1 FY26',
            'target': 0.60, 'targetFY': '0.60',
            'pctToTarget': round((1 - (0.84 - 0.60) / 0.60) * 100),
            'delta': '-0.18', 'deltaQoQ': '-0.06', 'trend': 'down',
            'trend5Q': [1.24, 1.12, 1.02, 0.94, 0.84],
            'system': 'Genesys CX', 'systemFull': 'Genesys Cloud CX — Complaint Management',
            'benchmark': 0.72, 'benchmarkLabel': 'Airtel complaint rate',
            'rank': 3, 'rankOf': 5,
            'insight': 'Proactive network SMS alerts reducing billing complaint volume significantly.',
            'risk': '5G handset compatibility complaints rising — new category of customer issue.',
            'opportunity': 'Self-serve complaint resolution portal could deflect 40% of TRAI escalations.',
            'formula': 'Complaints Received / Average Subscribers × 100',
            'tags': ['CX', 'TRAI', 'Monthly'],
        },
        # ── PROCUREMENT ──────────────────────────────────────────────────────
        {
            'id': 'vendor-sla', 'label': 'Vendor SLA Breach Count', 'businessLine': 'procurement',
            'value': 18, 'unit': 'breaches', 'period': 'Q1 FY26',
            'target': 10, 'targetFY': '< 10',
            'pctToTarget': round((1 - (18 - 10) / 10) * 100),
            'delta': '-6', 'deltaQoQ': '-2', 'trend': 'down',
            'trend5Q': [32, 28, 24, 21, 18],
            'system': 'SAP Ariba', 'systemFull': 'SAP Ariba — Vendor Performance Management',
            'benchmark': 12, 'benchmarkLabel': 'Industry best practice',
            'rank': 4, 'rankOf': 5,
            'insight': 'Automated SLA monitoring reducing breach detection time from 14 to 2 days.',
            'risk': 'Huawei OSS API latency degradation may constitute SLA breach if not resolved.',
            'opportunity': 'Vendor renegotiation cycle Q3 FY26 — 12 contracts up for renewal.',
            'formula': 'Count of unique vendor SLA breaches formally logged in contract period',
            'tags': ['Procurement', 'Vendor', 'Quarterly'],
        },
    ]

    return kpis

# ─────────────────────────────────────────────────────────────────────────────
# 6. GENERATE RAFM ALERTS
# ─────────────────────────────────────────────────────────────────────────────

def generate_rafm_alerts():
    return [
        {
            'id': 'RA001', 'severity': 'CRITICAL', 'category': 'Interconnect',
            'title': 'Interconnect Billing Discrepancy — Jio',
            'amount': '₹4.8 Cr', 'circle': 'Pan-India',
            'description': 'CDR reconciliation gap of ₹4.8 Cr identified between Apex outbound IUC records and Jio settlement statements for Q1 FY26. Gap widening vs Q4 FY25 (₹2.1 Cr). Potential billing system mis-synchronisation.',
            'age': 12, 'assignee': 'Revenue Assurance Team',
            'trend': [1.2, 1.8, 2.4, 3.1, 4.8],
            'recommendedAction': 'Initiate formal CDR audit with Jio counterpart. Escalate to COAI arbitration if unresolved in 7 days.',
            'potentialSaving': '₹4.8 Cr recovery + ₹1.2 Cr interest',
        },
        {
            'id': 'RA002', 'severity': 'CRITICAL', 'category': 'Procurement Fraud',
            'title': 'Split PO Detected — CloudHost Infra Ltd',
            'amount': '₹1.92 Cr', 'circle': 'Corporate',
            'description': '4 purchase orders raised to CloudHost Infra Ltd totalling ₹1.92 Cr within 48 hours — each below ₹50L approval threshold. Pattern consistent with deliberate PO splitting to bypass CFO approval. Vendor risk score 14/100.',
            'age': 8, 'assignee': 'Internal Audit',
            'trend': [0, 0, 0, 0, 1.92],
            'recommendedAction': 'Freeze all CloudHost POs pending investigation. Initiate vendor debarment process. File SAR if fraud confirmed.',
            'potentialSaving': '₹1.92 Cr recovery + vendor debarment',
        },
        {
            'id': 'RA003', 'severity': 'HIGH', 'category': 'TAP File',
            'title': 'TAP File Leakage — Zone 3 Roaming',
            'amount': '₹1.2 Cr', 'circle': 'UP East, Bihar',
            'description': 'Roaming TAP files from Zone 3 (UP East + Bihar) showing 18% volume gap vs estimated roaming traffic. ₹1.2 Cr in unbilled roaming revenue identified. Possible TAP file transmission failure or billing system lag.',
            'age': 5, 'assignee': 'RAFM Operations',
            'trend': [0.3, 0.5, 0.7, 0.9, 1.2],
            'recommendedAction': 'Reprocess TAP files from affected period. Validate with roaming partner DCH. Recover unbilled revenue in next settlement cycle.',
            'potentialSaving': '₹1.2 Cr in recoverable roaming revenue',
        },
        {
            'id': 'RA004', 'severity': 'HIGH', 'category': 'Prepaid Leakage',
            'title': 'Prepaid Credit Leakage — Free Data Exploit',
            'amount': '₹0.84 Cr', 'circle': 'Maharashtra',
            'description': 'Anomalous pattern detected: 142,000 prepaid subscribers consuming 8.4x average data with zero revenue. SIM clusters showing usage spike post midnight — consistent with free data exploit via promotional plan stacking.',
            'age': 3, 'assignee': 'Fraud Management',
            'trend': [0.1, 0.2, 0.4, 0.62, 0.84],
            'recommendedAction': 'Suspend affected MSISDNs pending investigation. Patch promotional plan stacking vulnerability. Recover ₹0.84 Cr from reactivation deposits.',
            'potentialSaving': '₹0.84 Cr + ongoing leakage prevention ~₹2.4 Cr/quarter',
        },
        {
            'id': 'RA005', 'severity': 'HIGH', 'category': 'SIM Box Fraud',
            'title': 'SIM Box Fraud — UP East Circle',
            'amount': '₹0.6 Cr', 'circle': 'UP East',
            'description': 'Traffic pattern analysis identifies 3 SIM box locations in Lucknow district converting international VoIP to local PSTN calls — bypassing IUC. 1,840 SIMs involved. ₹0.6 Cr IUC revenue loss in 30 days.',
            'age': 7, 'assignee': 'Fraud Intelligence Unit',
            'trend': [0.08, 0.14, 0.28, 0.42, 0.60],
            'recommendedAction': 'Blacklist 1,840 SIMs. File FIR with UP Police Cyber Cell. Implement CLI-based SIM box detection on remaining traffic.',
            'potentialSaving': '₹0.6 Cr/month ongoing + IUC recovery',
        },
        {
            'id': 'RA006', 'severity': 'MEDIUM', 'category': 'Spectrum',
            'title': 'Spectrum Underutilisation — Bihar & Jharkhand',
            'amount': '₹8.2 Cr annual', 'circle': 'Bihar',
            'description': 'Bihar circle utilising only 48% of licensed 1800MHz spectrum capacity while paying full SUC (Spectrum Usage Charge). Annual overcharge estimated at ₹8.2 Cr. Spectrum could be refarmed to 4G or shared with tower partner.',
            'age': 45, 'assignee': 'Network Strategy',
            'trend': [8.2, 8.2, 8.2, 8.2, 8.2],
            'recommendedAction': 'Initiate spectrum refarming plan. Explore spectrum sharing MoU with Vi for Bihar circle. File optimisation plan with DoT.',
            'potentialSaving': '₹8.2 Cr/year in spectrum cost reduction',
        },
        {
            'id': 'RA007', 'severity': 'MEDIUM', 'category': 'Vendor',
            'title': 'Duplicate Invoice — TowerCo Solutions',
            'amount': '₹0.32 Cr', 'circle': 'Rajasthan',
            'description': 'AP automation flagged 14 duplicate invoices from TowerCo Solutions for tower rental in Rajasthan circle — same period, same amount, different invoice numbers. Total duplicates: ₹32.4 Lakhs. Vendor notified.',
            'age': 2, 'assignee': 'Accounts Payable',
            'trend': [0, 0, 0, 0, 0.32],
            'recommendedAction': 'Withhold payment on duplicate invoices. Reconcile with TowerCo. Strengthen 3-way match process in SAP.',
            'potentialSaving': '₹0.32 Cr direct recovery',
        },
    ]

# ─────────────────────────────────────────────────────────────────────────────
# 7. GENERATE COST ANOMALIES (for Cost Intelligence page)
# ─────────────────────────────────────────────────────────────────────────────

def generate_cost_anomalies(circle_data):
    anomalies = []

    # Rule 1: Spectrum underutilisation (< 60% utilisation)
    for c in circle_data:
        if c['spectrumUtil'] < 0.60:
            annual_saving = round(c['spectrumCostCr'] * (1 - c['spectrumUtil']) * 0.8 * 4, 1)
            confidence = round(85 + (0.60 - c['spectrumUtil']) * 100, 0)
            anomalies.append({
                'id': 'CA_SPEC_' + c['id'],
                'category': 'Spectrum Waste',
                'severity': 'HIGH' if c['spectrumUtil'] < 0.50 else 'MEDIUM',
                'circle': c['name'],
                'title': 'Spectrum underutilisation · ' + c['name'],
                'description': c['name'] + ' circle utilising only ' + str(round(c['spectrumUtil'] * 100)) + '% of licensed spectrum capacity while paying full SUC. Refarming or sharing could unlock significant cost savings.',
                'savingCr': annual_saving,
                'savingLabel': '₹' + str(annual_saving) + ' Cr/year',
                'confidence': int(min(98, confidence)),
                'rootCause': str(round(c['spectrumUtil'] * 100)) + '% spectrum utilisation vs 60% threshold · ₹' + str(c['spectrumCostCr']) + ' Cr/quarter SUC',
                'action': 'Initiate spectrum refarming or sharing MoU · File optimisation plan with DoT',
                'timeToResolve': '3-6 months',
            })

    # Rule 2: High OpEx circles (> 80 ₹/sub — bottom quartile)
    all_opex = sorted([c['opexPerSub'] for c in circle_data])
    p75_opex = all_opex[int(len(all_opex) * 0.75)]
    for c in circle_data:
        if c['opexPerSub'] > p75_opex:
            benchmark_opex = all_opex[int(len(all_opex) * 0.25)]
            excess_per_sub = c['opexPerSub'] - benchmark_opex
            annual_saving = round(excess_per_sub * c['subs_trend'][-1] * 12 / 1000, 1)
            anomalies.append({
                'id': 'CA_OPEX_' + c['id'],
                'category': 'OpEx Inefficiency',
                'severity': 'MEDIUM',
                'circle': c['name'],
                'title': 'High cost-per-subscriber · ' + c['name'],
                'description': c['name'] + ' has OpEx of ₹' + str(c['opexPerSub']) + '/subscriber vs network average ₹' + str(benchmark_opex) + '. Cost digitalisation and network automation could close this gap.',
                'savingCr': annual_saving,
                'savingLabel': '₹' + str(annual_saving) + ' Cr/year',
                'confidence': 78,
                'rootCause': '₹' + str(c['opexPerSub']) + '/sub vs ₹' + str(benchmark_opex) + '/sub benchmark · ' + str(round(c['subs_trend'][-1], 1)) + 'M subscribers affected',
                'action': 'Network sharing feasibility study · Field force automation · Tower co renegotiation',
                'timeToResolve': '6-12 months',
            })

    # Rule 3: High churn circles (> 1.8%) — customer acquisition cost waste
    for c in circle_data:
        if c['churn'] > 1.8:
            cac = 420  # ₹ per subscriber
            monthly_loss = round(c['churn'] / 100 * c['subs_trend'][-1] * 1e6 * cac / 1e7, 1)
            annual_saving = round(monthly_loss * 0.3 * 12, 1)  # 30% recoverable via retention
            anomalies.append({
                'id': 'CA_CHURN_' + c['id'],
                'category': 'Subscriber Acquisition Cost',
                'severity': 'HIGH' if c['churn'] > 2.2 else 'MEDIUM',
                'circle': c['name'],
                'title': 'High churn driving CAC waste · ' + c['name'],
                'description': c['name'] + ' churn at ' + str(c['churn']) + '% — well above 1.2% target. At ₹420 CAC per subscriber, monthly acquisition cost waste is ₹' + str(monthly_loss) + ' Cr. Retention programme could recover 30%.',
                'savingCr': annual_saving,
                'savingLabel': '₹' + str(annual_saving) + ' Cr/year',
                'confidence': 82,
                'rootCause': str(c['churn']) + '% monthly churn vs 1.2% target · ' + str(round(c['subs_trend'][-1], 1)) + 'M subs · ₹420 CAC',
                'action': 'Deploy targeted retention offers · Loyalty programme in ' + c['name'] + ' · Root cause: network quality or pricing',
                'timeToResolve': '2-4 months',
            })

    # Sort by saving potential descending
    anomalies.sort(key=lambda x: x['savingCr'], reverse=True)
    return anomalies

# ─────────────────────────────────────────────────────────────────────────────
# 8. REGULATORY FILINGS (enriched)
# ─────────────────────────────────────────────────────────────────────────────

def generate_regulatory_filings():
    return [
        {
            'id': 'REG001', 'title': 'TRAI QoS Report — Q1 FY26',
            'due': '2026-04-30', 'status': 'SUBMITTED', 'category': 'QoS',
            'authority': 'TRAI', 'readiness': 100, 'accentColor': '#00C0AE',
            'description': 'Quarterly Quality of Service benchmarking report covering all 22 licensed service areas. Includes network availability, call drop rate, data speed and customer satisfaction metrics.',
            'penalty': '₹50 Lakh per circle per quarter',
            'pendingItems': [],
            'filingHistory': [
                { 'quarter': 'Q4 FY25', 'date': '30 Jan 2026', 'status': 'SUBMITTED', 'score': 94 },
                { 'quarter': 'Q3 FY25', 'date': '30 Oct 2025', 'status': 'SUBMITTED', 'score': 91 },
                { 'quarter': 'Q2 FY25', 'date': '30 Jul 2025', 'status': 'SUBMITTED', 'score': 89 },
            ],
            'keyMetrics': [
                { 'label': 'Call Drop Rate',    'value': '1.42%',   'benchmark': '<2%',      'status': 'PASS' },
                { 'label': 'Data Throughput',   'value': '22.4 Mbps','benchmark': '>10 Mbps', 'status': 'PASS' },
                { 'label': 'Network Uptime',    'value': '99.94%',  'benchmark': '>99.5%',   'status': 'PASS' },
            ],
            'owner': 'Regulatory Affairs Team', 'nextDue': 'Q2 FY26 — 31 Jul 2026',
        },
        {
            'id': 'REG002', 'title': 'Spectrum Utilisation Report',
            'due': '2026-05-15', 'status': 'PENDING', 'category': 'Spectrum',
            'authority': 'DoT', 'readiness': 45, 'accentColor': '#F59E0B',
            'description': 'Annual spectrum utilisation efficiency report covering all licensed bands — 700 MHz, 1800 MHz, 2100 MHz, 2300 MHz and 3500 MHz.',
            'penalty': '₹1 Cr per band per month of delay',
            'pendingItems': [
                '3500 MHz band utilisation data pending from Network OSS',
                'Coverage map generation for 5 circles not complete',
                'DoT portal submission credentials need renewal',
            ],
            'filingHistory': [
                { 'quarter': 'FY25', 'date': '12 May 2025', 'status': 'SUBMITTED', 'score': 78 },
                { 'quarter': 'FY24', 'date': '18 May 2024', 'status': 'SUBMITTED', 'score': 72 },
            ],
            'keyMetrics': [
                { 'label': '700 MHz Utilisation',  'value': '78%', 'benchmark': '>60%', 'status': 'PASS' },
                { 'label': '3500 MHz Utilisation', 'value': '64%', 'benchmark': '>50%', 'status': 'PASS' },
                { 'label': 'Coverage Obligation',  'value': '87%', 'benchmark': '>90%', 'status': 'FAIL' },
            ],
            'owner': 'Spectrum Management Team', 'nextDue': 'FY27 — 15 May 2027',
        },
        {
            'id': 'REG003', 'title': 'AGR Revenue Share — Q1 FY26',
            'due': '2026-04-15', 'status': 'SUBMITTED', 'category': 'Revenue Share',
            'authority': 'DoT', 'readiness': 100, 'accentColor': '#00C0AE',
            'description': 'Adjusted Gross Revenue self-assessment and licence fee payment for Q1 FY26. Licence fee at 8% and spectrum usage charge at applicable rates.',
            'penalty': 'Interest at 12% p.a. + penalty up to 50% of dues',
            'pendingItems': [],
            'filingHistory': [
                { 'quarter': 'Q4 FY25', 'date': '15 Jan 2026', 'status': 'SUBMITTED', 'score': 100 },
                { 'quarter': 'Q3 FY25', 'date': '15 Oct 2025', 'status': 'SUBMITTED', 'score': 100 },
                { 'quarter': 'Q2 FY25', 'date': '15 Jul 2025', 'status': 'SUBMITTED', 'score': 100 },
            ],
            'keyMetrics': [
                { 'label': 'AGR Amount',    'value': '₹3,420 Cr', 'benchmark': 'Self-assessed', 'status': 'PASS' },
                { 'label': 'Licence Fee',   'value': '₹274 Cr',   'benchmark': '8% of AGR',    'status': 'PASS' },
                { 'label': 'SUC Payment',   'value': '₹68 Cr',    'benchmark': 'Band-wise rate','status': 'PASS' },
            ],
            'owner': 'Finance & Legal Team', 'nextDue': 'Q2 FY26 — 15 Jul 2026',
        },
        {
            'id': 'REG004', 'title': 'DoT 5G Rollout Progress Report',
            'due': '2026-06-30', 'status': 'DUE', 'category': '5G',
            'authority': 'DoT', 'readiness': 20, 'accentColor': '#FD349C',
            'description': 'Semi-annual 5G rollout progress report against committed rollout obligations under spectrum auction terms.',
            'penalty': '₹10 Cr per circle for missed rollout milestones',
            'pendingItems': [
                'Circle-wise 5G BTS count reconciliation with Huawei OSS pending',
                'Enterprise 5G deployment certificates from 3 circles missing',
                'Indoor coverage test reports for Mumbai and Delhi not received',
                'Population coverage calculation methodology to be confirmed with DoT',
            ],
            'filingHistory': [
                { 'quarter': 'H2 FY25', 'date': '30 Dec 2025', 'status': 'SUBMITTED', 'score': 62 },
            ],
            'keyMetrics': [
                { 'label': '5G BTS Deployed',      'value': '12,840', 'benchmark': '14,000 target', 'status': 'FAIL' },
                { 'label': 'Population Coverage',   'value': '42.8%',  'benchmark': '50% target',   'status': 'FAIL' },
                { 'label': 'Enterprise Sites',      'value': '284',    'benchmark': '300 target',   'status': 'FAIL' },
            ],
            'owner': 'Network & Regulatory Team', 'nextDue': 'H1 FY27 — 30 Jun 2027',
        },
    ]

# ─────────────────────────────────────────────────────────────────────────────
# 9. ISSUES LOG
# ─────────────────────────────────────────────────────────────────────────────

def generate_issues_log():
    return [
        {
            'id': 'ISS-2025-0035', 'type': 'Connector', 'source': '5G Dashboard KPI Integration',
            'priority': 'high', 'status': 'in-progress', 'raisedBy': 'Network Team',
            'raisedAt': '08 Jun 2026 · 11:20 IST', 'assignedTo': 'KPMG GRCS — Managed Services',
            'slaRemaining': '3 days',
            'description': 'New 5G performance KPIs from Huawei OSS need to be mapped into the Network business line tab. Schema validation in progress.',
        },
        {
            'id': 'ISS-2025-0036', 'type': 'Data Quality', 'source': 'SAP-Subex Data Reconciliation',
            'priority': 'medium', 'status': 'open', 'raisedBy': 'Finance Team',
            'raisedAt': '09 Jun 2026 · 14:05 IST', 'assignedTo': 'KPMG GRCS — Managed Services',
            'slaRemaining': '7 days',
            'description': 'Revenue figures from SAP ERP and Subex RAID show a variance of ₹1.2 Cr for May 2026. Requires reconciliation before quarter close.',
        },
        {
            'id': 'ISS-2025-0037', 'type': 'Connector', 'source': 'Huawei OSS API Latency >500ms',
            'priority': 'high', 'status': 'in-progress', 'raisedBy': 'Platform Monitoring',
            'raisedAt': '10 Jun 2026 · 09:42 IST', 'assignedTo': 'KPMG GRCS — Managed Services',
            'slaRemaining': '1 day',
            'description': 'Huawei OSS connector response times degraded from 28ms to 540ms, impacting Network KPI refresh frequency. Vendor ticket raised.',
        },
        {
            'id': 'ISS-2025-0034', 'type': 'Data Quality', 'source': 'TAP File South Zone Recovery',
            'priority': 'medium', 'status': 'resolved', 'raisedBy': 'RAFM Team',
            'raisedAt': '02 Jun 2026 · 16:30 IST', 'assignedTo': 'KPMG GRCS — Managed Services',
            'slaRemaining': 'Resolved',
            'description': 'Roaming TAP files for South Zone circles failed to load for 3 days. Files recovered and reprocessed; no revenue impact identified.',
        },
    ]

# ─────────────────────────────────────────────────────────────────────────────
# 10. CONNECTOR DATA
# ─────────────────────────────────────────────────────────────────────────────

def generate_connector_data():
    return [
        { 'id': 'C01', 'name': 'SAP ERP',           'type': 'ERP',          'status': 'live',    'lastSync': '2 min ago',  'records': '2.4M', 'latency': '28ms',  'uptime': '99.98%' },
        { 'id': 'C02', 'name': 'Oracle Financials',  'type': 'Finance',      'status': 'live',    'lastSync': '5 min ago',  'records': '840K', 'latency': '42ms',  'uptime': '99.94%' },
        { 'id': 'C03', 'name': 'Siebel CRM',         'type': 'CRM',          'status': 'live',    'lastSync': '1 min ago',  'records': '312M', 'latency': '18ms',  'uptime': '99.99%' },
        { 'id': 'C04', 'name': 'Huawei OSS',         'type': 'Network OSS',  'status': 'live',    'lastSync': '30 sec ago', 'records': '184K', 'latency': '540ms', 'uptime': '99.82%' },
        { 'id': 'C05', 'name': 'Nokia NetAct',       'type': 'Network OSS',  'status': 'live',    'lastSync': '3 min ago',  'records': '48K',  'latency': '64ms',  'uptime': '99.91%' },
        { 'id': 'C06', 'name': 'Subex RAID',         'type': 'RAFM',         'status': 'warning', 'lastSync': '18 min ago', 'records': '9.2M', 'latency': '820ms', 'uptime': '98.84%' },
        { 'id': 'C07', 'name': 'Workday HCM',        'type': 'HRIS',         'status': 'live',    'lastSync': '4 min ago',  'records': '48.2K','latency': '38ms',  'uptime': '99.96%' },
        { 'id': 'C08', 'name': 'SAP Ariba',          'type': 'Procurement',  'status': 'live',    'lastSync': '6 min ago',  'records': '1.84M','latency': '52ms',  'uptime': '99.92%' },
        { 'id': 'C09', 'name': 'Internal GRC',       'type': 'Compliance',   'status': 'live',    'lastSync': '8 min ago',  'records': '4.2K', 'latency': '22ms',  'uptime': '99.88%' },
        { 'id': 'C10', 'name': 'Genesys CX',         'type': 'Contact Centre','status': 'live',   'lastSync': '2 min ago',  'records': '28.4M','latency': '31ms',  'uptime': '99.97%' },
    ]

# ─────────────────────────────────────────────────────────────────────────────
# 11. VENDOR DATA
# ─────────────────────────────────────────────────────────────────────────────

def generate_vendor_data():
    return [
        { 'id': 'V01', 'name': 'Huawei Technologies',    'category': 'Network Equipment', 'spend': 840.2, 'risk': 42, 'flag': False, 'contracts': 8,  'status': 'active' },
        { 'id': 'V02', 'name': 'Nokia Solutions',         'category': 'Network Equipment', 'spend': 420.8, 'risk': 28, 'flag': False, 'contracts': 5,  'status': 'active' },
        { 'id': 'V03', 'name': 'Ericsson India',          'category': 'Network Equipment', 'spend': 380.4, 'risk': 22, 'flag': False, 'contracts': 4,  'status': 'active' },
        { 'id': 'V04', 'name': 'TowerCo Solutions',       'category': 'Passive Infra',     'spend': 280.1, 'risk': 38, 'flag': True,  'contracts': 12, 'status': 'review' },
        { 'id': 'V05', 'name': 'CloudHost Infra Ltd',     'category': 'IT Infrastructure', 'spend': 192.0, 'risk': 14, 'flag': True,  'contracts': 4,  'status': 'suspended' },
        { 'id': 'V06', 'name': 'Cisco Systems India',     'category': 'IT Infrastructure', 'spend': 164.8, 'risk': 18, 'flag': False, 'contracts': 3,  'status': 'active' },
        { 'id': 'V07', 'name': 'Tata Consultancy Svcs',  'category': 'IT Services',       'spend': 142.4, 'risk': 12, 'flag': False, 'contracts': 6,  'status': 'active' },
        { 'id': 'V08', 'name': 'Infosys Limited',         'category': 'IT Services',       'spend': 118.6, 'risk': 15, 'flag': False, 'contracts': 4,  'status': 'active' },
    ]

# ─────────────────────────────────────────────────────────────────────────────
# 12. ARPU CHART DATA
# ─────────────────────────────────────────────────────────────────────────────

def generate_arpu_chart_data(kpi_master):
    arpu_kpi = next((k for k in kpi_master if k['id'] == 'arpu'), None)
    months = ['Jul\'24','Aug','Sep','Oct','Nov','Dec','Jan\'25','Feb','Mar','Apr','May','Jun']
    base_arpu = 162
    historical = seasonal_walk(base_arpu, 12, drift=0.012, vol=0.008, seed_offset=200)
    forecast   = seasonal_walk(historical[-1], 3, drift=0.018, vol=0.006, seed_offset=201)
    return {
        'months':     months,
        'historical': [round(v) for v in historical],
        'forecast':   [round(v) for v in forecast],
    }

# ─────────────────────────────────────────────────────────────────────────────
# 13. COMPETITOR DATA
# ─────────────────────────────────────────────────────────────────────────────

def generate_competitor_data():
    return [
        { 'name': 'Apex',   'arpu': 181, 'churn': 1.42, 'ebitdaMargin': 34.6, 'share': 22.4, 'color': '#00C0AE' },
        { 'name': 'Airtel', 'arpu': 194, 'churn': 1.28, 'ebitdaMargin': 38.1, 'share': 26.4, 'color': '#1E49E2' },
        { 'name': 'Jio',    'arpu': 168, 'churn': 1.15, 'ebitdaMargin': 38.8, 'share': 34.5, 'color': '#00B8F5' },
        { 'name': 'Vi',     'arpu': 156, 'churn': 2.10, 'ebitdaMargin': 14.2, 'share': 14.2, 'color': '#FD349C' },
        { 'name': 'BSNL',   'arpu': 112, 'churn': 2.84, 'ebitdaMargin': -8.4, 'share': 2.5,  'color': '#8A9BB0' },
    ]

# ─────────────────────────────────────────────────────────────────────────────
# 14. NETWORK KPIs (for PDF)
# ─────────────────────────────────────────────────────────────────────────────

def generate_network_kpis():
    return {
        'callDropRate':     1.42,
        'dataSpeed4G':      22.4,
        'dataSpeed5G':      168,
        'networkUptime':    99.94,
        'voLTEPenetration': 68.4,
        'fiveGCircles':     12,
        'totalSites':       184200,
        'fiberedSites':     82318,
    }

# ─────────────────────────────────────────────────────────────────────────────
# 15. REVENUE BREAKDOWN
# ─────────────────────────────────────────────────────────────────────────────

def generate_revenue_breakdown(pl_data):
    latest_rev = pl_data[-1]['revenue']
    return [
        { 'segment': 'Mobile Voice',          'revenue': round(latest_rev * 0.28), 'growth': '+4.2%',  'color': '#00C0AE' },
        { 'segment': 'Mobile Data',           'revenue': round(latest_rev * 0.38), 'growth': '+18.4%', 'color': '#00B8F5' },
        { 'segment': 'Enterprise & B2B',      'revenue': round(latest_rev * 0.18), 'growth': '+22.8%', 'color': '#1E49E2' },
        { 'segment': 'Fixed Broadband',       'revenue': round(latest_rev * 0.08), 'growth': '+31.4%', 'color': '#7213EA' },
        { 'segment': 'Roaming & IUC',         'revenue': round(latest_rev * 0.05), 'growth': '-2.1%',  'color': '#F59E0B' },
        { 'segment': 'Digital & VAS',         'revenue': round(latest_rev * 0.03), 'growth': '+8.6%',  'color': '#FD349C' },
    ]

# ─────────────────────────────────────────────────────────────────────────────
# 16. SCENARIO BASE
# ─────────────────────────────────────────────────────────────────────────────

def generate_scenario_base(pl_data):
    latest = pl_data[-1]
    return {
        'revenue':    latest['revenue'],
        'ebitda':     latest['ebitda'],
        'ebitdaPct':  latest['ebitdaMargin'],
        'fcf':        latest['fcf'],
        'spectrumFee': latest['spectrumFee'],
    }

# ─────────────────────────────────────────────────────────────────────────────
# MAIN: GENERATE AND WRITE data.js
# ─────────────────────────────────────────────────────────────────────────────

def to_js(val):
    """Convert Python value to JS literal."""
    if isinstance(val, bool):
        return 'true' if val else 'false'
    if isinstance(val, (int, float)):
        return str(val)
    if isinstance(val, str):
        return json.dumps(val)
    if isinstance(val, list):
        items = ',\n    '.join(to_js(v) for v in val)
        return '[\n    ' + items + '\n]'
    if isinstance(val, dict):
        pairs = ',\n    '.join(json.dumps(k) + ': ' + to_js(v) for k, v in val.items())
        return '{\n    ' + pairs + '\n}'
    return json.dumps(val)

def main():
    print('Generating Meridian V6 data...')

    circle_data    = generate_circle_data()
    pl_data        = generate_quarterly_pl(circle_data)
    kpi_master     = generate_kpi_master(circle_data, pl_data)
    rafm_alerts    = generate_rafm_alerts()
    cost_anomalies = generate_cost_anomalies(circle_data)
    reg_filings    = generate_regulatory_filings()
    issues_log     = generate_issues_log()
    connector_data = generate_connector_data()
    vendor_data    = generate_vendor_data()
    arpu_chart     = generate_arpu_chart_data(kpi_master)
    competitor     = generate_competitor_data()
    network_kpis   = generate_network_kpis()
    revenue_bdown  = generate_revenue_breakdown(pl_data)
    scenario_base  = generate_scenario_base(pl_data)

    # Summary stats for Cost Intelligence page
    total_saving = round(sum(a['savingCr'] for a in cost_anomalies), 1)
    critical_count = len([a for a in cost_anomalies if a['severity'] == 'CRITICAL' or
                          (a['savingCr'] > 5)])
    circles_flagged = len(set(a['circle'] for a in cost_anomalies))

    js = f'''/* ============================================================
   MERIDIAN V6 · DATA.JS
   Auto-generated by generate_data.py — DO NOT EDIT MANUALLY
   Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
   Seed: 42 | Circles: {len(circle_data)} | KPIs: {len(kpi_master)} | Anomalies: {len(cost_anomalies)}
   ============================================================ */

/* ── CIRCLE DATA ─────────────────────────────────────────── */
var CIRCLE_DATA = {json.dumps(circle_data, indent=2)};

/* ── QUARTERLY P&L ───────────────────────────────────────── */
var QUARTERLY_PL = {json.dumps(pl_data, indent=2)};

/* ── KPI MASTER ──────────────────────────────────────────── */
var KPI_MASTER = {json.dumps(kpi_master, indent=2)};

/* ── RAFM ALERTS ─────────────────────────────────────────── */
var RAFM_ALERTS = {json.dumps(rafm_alerts, indent=2)};

/* ── COST ANOMALIES (V6 — Cost Intelligence Page) ────────── */
var COST_ANOMALIES = {json.dumps(cost_anomalies, indent=2)};
var COST_INTELLIGENCE_SUMMARY = {{
    totalSavingCr:   {total_saving},
    anomalyCount:    {len(cost_anomalies)},
    criticalCount:   {critical_count},
    circlesFlagged:  {circles_flagged},
    lastScanMinutes: 2,
    dataPointsAnalysed: 847,
    recoveryRatePct: 73,
}};

/* ── REGULATORY FILINGS ──────────────────────────────────── */
var REGULATORY_FILINGS = {json.dumps(reg_filings, indent=2)};

/* ── ISSUES LOG ──────────────────────────────────────────── */
var ISSUES_LOG = {json.dumps(issues_log, indent=2)};

/* ── CONNECTOR DATA ──────────────────────────────────────── */
var CONNECTOR_DATA_LIST = {json.dumps(connector_data, indent=2)};

/* ── VENDOR DATA ─────────────────────────────────────────── */
var VENDOR_DATA = {json.dumps(vendor_data, indent=2)};

/* ── ARPU CHART DATA ─────────────────────────────────────── */
var ARPU_CHART_DATA = {json.dumps(arpu_chart, indent=2)};

/* ── COMPETITOR DATA ─────────────────────────────────────── */
var COMPETITOR_DATA = {json.dumps(competitor, indent=2)};

/* ── NETWORK KPIs (Board Pack PDF) ──────────────────────── */
var NETWORK_KPIS = {json.dumps(network_kpis, indent=2)};

/* ── REVENUE BREAKDOWN ───────────────────────────────────── */
var REVENUE_BREAKDOWN = {json.dumps(revenue_bdown, indent=2)};

/* ── SCENARIO BASE ───────────────────────────────────────── */
var SCENARIO_BASE = {json.dumps(scenario_base, indent=2)};

/* ── BUSINESS LINES (metadata) ───────────────────────────── */
var BUSINESS_LINES = [
    {{ id: 'finance',     label: 'Finance & Treasury',          icon: '$' }},
    {{ id: 'commercial',  label: 'Commercial & Revenue',         icon: '📈' }},
    {{ id: 'network',     label: 'Network & Technology',         icon: '📡' }},
    {{ id: 'rafm',        label: 'Revenue Assurance & Fraud',    icon: '🛡' }},
    {{ id: 'hr',          label: 'HR & Workforce',               icon: '👤' }},
    {{ id: 'procurement', label: 'Procurement & Vendor',         icon: '📦' }},
    {{ id: 'regulatory',  label: 'Regulatory & Compliance',      icon: '📅' }},
    {{ id: 'cx',          label: 'Customer Experience',          icon: '💬' }},
];

/* ── ENGINE DATA (Platform Health) ──────────────────────── */
var ENGINE_DATA = [
    {{ name: 'KPI Aggregation Engine',  status: 'live',    uptime: '99.98%', latency: '12ms',   throughput: '8.4M KPIs/hr' }},
    {{ name: 'Alert Detection Engine',  status: 'live',    uptime: '99.91%', latency: '22ms',   throughput: '9.2M/hr' }},
    {{ name: 'Regulatory Filing Engine',status: 'live',    uptime: '99.78%', latency: '88ms',   throughput: '4.2K/day' }},
    {{ name: 'AI Inference Engine',     status: 'live',    uptime: '99.84%', latency: '240ms',  throughput: '12 insights/hr' }},
    {{ name: 'CDR Reconciliation',      status: 'live',    uptime: '99.72%', latency: '480ms',  throughput: '2.4B records/day' }},
    {{ name: 'TAP File Processor',      status: 'warning', uptime: '98.42%', latency: '1240ms', throughput: '840K files/day' }},
    {{ name: 'PDF Report Generator',    status: 'live',    uptime: '99.96%', latency: '2800ms', throughput: '48 packs/day' }},
    {{ name: 'Anomaly Detection AI',    status: 'live',    uptime: '99.88%', latency: '380ms',  throughput: '847 points/scan' }},
    {{ name: 'Data Sync Orchestrator',  status: 'live',    uptime: '99.94%', latency: '8ms',    throughput: '10 connectors' }},
];

/* ── LEGACY COMPAT ───────────────────────────────────────── */
var KPI_DATA = KPI_MASTER.filter(function(k) {{
    return ['arpu','churn','ebitda-margin','fcf','subscribers','5g-coverage'].indexOf(k.id) > -1;
}}).map(function(k) {{
    return {{ id: k.id, label: k.label, value: k.value, unit: k.unit, delta: k.delta, trend: k.trend, system: k.system }};
}});

/* ── WINDOW EXPORTS ──────────────────────────────────────── */
window.CIRCLE_DATA             = CIRCLE_DATA;
window.QUARTERLY_PL            = QUARTERLY_PL;
window.KPI_MASTER              = KPI_MASTER;
window.KPI_DATA                = KPI_DATA;
window.RAFM_ALERTS             = RAFM_ALERTS;
window.COST_ANOMALIES          = COST_ANOMALIES;
window.COST_INTELLIGENCE_SUMMARY = COST_INTELLIGENCE_SUMMARY;
window.REGULATORY_FILINGS      = REGULATORY_FILINGS;
window.ISSUES_LOG              = ISSUES_LOG;
window.CONNECTOR_DATA_LIST     = CONNECTOR_DATA_LIST;
window.VENDOR_DATA             = VENDOR_DATA;
window.ARPU_CHART_DATA         = ARPU_CHART_DATA;
window.COMPETITOR_DATA         = COMPETITOR_DATA;
window.NETWORK_KPIS            = NETWORK_KPIS;
window.REVENUE_BREAKDOWN       = REVENUE_BREAKDOWN;
window.SCENARIO_BASE           = SCENARIO_BASE;
window.BUSINESS_LINES          = BUSINESS_LINES;
window.ENGINE_DATA             = ENGINE_DATA;
'''

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        f.write(js)

    print(f'✓ Written to {OUTPUT_PATH}')
    print(f'✓ {len(circle_data)} circles · {len(kpi_master)} KPIs · {len(rafm_alerts)} alerts · {len(cost_anomalies)} cost anomalies')
    print(f'✓ Total identified savings: ₹{total_saving} Cr across {circles_flagged} circles')
    print(f'✓ 8 quarters of P&L · {len(reg_filings)} filings · {len(issues_log)} issues · {len(connector_data)} connectors')

if __name__ == '__main__':
    main()
