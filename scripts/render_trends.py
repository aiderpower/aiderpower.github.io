#!/usr/bin/env python3
"""把 data/trends/*.json 渲染成图表，供分析报告引用。"""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / 'data' / 'trends'
OUT = BASE / 'docs' / 'trends'
OUT.mkdir(parents=True, exist_ok=True)

COLORS = ['#b45309', '#0e7490', '#7c3aed', '#16a34a', '#dc2626']

def load(name):
    return json.loads((DATA / f'{name}.json').read_text(encoding='utf-8'))

def line_chart(name, title, ylabel='Search interest (0-100)'):
    d = load(name)
    kws = list(d.get('avg', {}).keys())
    if not kws and d.get('series'):
        kws = [k for k in d['series'][0].keys() if k != 'date']
    fig, ax = plt.subplots(figsize=(10, 4.2))
    for i, kw in enumerate(kws):
        xs = [r['date'] for r in d['series']]
        ys = [r.get(kw, 0) for r in d['series']]
        ax.plot(xs, ys, label=f'{kw} (avg {d.get("avg", {}).get(kw, "")})',
                color=COLORS[i % len(COLORS)], linewidth=1.8)
    ax.set_title(title, fontsize=13, fontweight='bold', loc='left')
    ax.set_ylabel(ylabel, fontsize=9)
    ax.legend(fontsize=8, loc='best')
    ax.grid(alpha=0.25)
    ax.tick_params(axis='x', labelrotation=45, labelsize=7)
    ax.tick_params(axis='y', labelsize=8)
    # 只显示部分 x 标签
    n = len(xs)
    step = max(1, n // 8)
    for label in ax.xaxis.get_ticklabels()[::step]:
        label.set_visible(True)
    for label in ax.xaxis.get_ticklabels():
        label.set_visible(False)
    for label in ax.xaxis.get_ticklabels()[::step]:
        label.set_visible(True)
    plt.tight_layout()
    p = OUT / f'{name}.png'
    fig.savefig(p, dpi=150)
    plt.close(fig)
    print('chart:', p.name)

def bar_chart(name, title):
    d = load(name)
    regions = d['top_regions'][:15]
    labels = [f"{r['region']} ({r['code']})" for r in regions][::-1]
    vals = [r['interest'] for r in regions][::-1]
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(labels, vals, color='#b45309', alpha=0.85)
    ax.set_title(title, fontsize=13, fontweight='bold', loc='left')
    ax.set_xlabel('Search interest (0-100)', fontsize=9)
    ax.tick_params(axis='y', labelsize=8)
    ax.tick_params(axis='x', labelsize=8)
    ax.grid(axis='x', alpha=0.25)
    for b in bars:
        ax.text(b.get_width() + 1, b.get_y() + b.get_height()/2, str(int(b.get_width())),
                va='center', fontsize=7)
    plt.tight_layout()
    p = OUT / f'{name}.png'
    fig.savefig(p, dpi=150)
    plt.close(fig)
    print('chart:', p.name)

for name, title in [
    ('cmp_duty_terms', 'Duty Rating Terms — 12-Month Trend'),
    ('cmp_selection', 'Selection-Intent Keywords — 12-Month Trend'),
    ('cmp_pain', 'Pain-Point Keywords — 12-Month Trend'),
    ('cmp_fuel', 'Generator Fuel / Type Terms — 12-Month Trend'),
    ('longterm_5y', 'Diesel Generator vs ATS — 5-Year Trend'),
    ('country_PK', 'Pakistan: diesel generator — 12-Month Trend'),
    ('country_ID', 'Indonesia: diesel generator — 12-Month Trend'),
    ('country_TR', 'Turkey: diesel generator — 12-Month Trend'),
]:
    line_chart(name, title)

for name, title in [
    ('geo_diesel_generator', 'diesel generator — Top Regions'),
    ('geo_generator_price', 'generator price — Top Regions'),
]:
    bar_chart(name, title)

print('done')
