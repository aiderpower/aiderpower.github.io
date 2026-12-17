#!/usr/bin/env python3
"""
拉取 Google Trends 真实数据，服务关键词选型决策。
数据源：trendspy（Google Trends 非官方 API）
输出：data/trends/*.json

方法论要点：
1. Trends 返回「相对搜索热度 0-100」，不是绝对搜索量。100=所选批次内的峰值。
2. 同一批次内词量级差距过大会把小词压扁（如 generator 把 diesel generator 压到 1）。
   → 因此同量级词放一批，宽泛词单独拉。
3. 不同批次数值不可横向比较，只能看各自批次内的相对关系与时间走势。
"""
import json
import time
from pathlib import Path

from trendspy import Trends

OUT = Path(__file__).resolve().parent.parent / 'data' / 'trends'
OUT.mkdir(parents=True, exist_ok=True)

tr = Trends()
tr.request_delay = 3

def save(name, obj):
    p = OUT / f'{name}.json'
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2, default=str), encoding='utf-8')
    print(f'  saved {p.name}')

def series(df):
    rows = []
    for ts, r in df.iterrows():
        rec = {'date': str(ts)[:10]}
        for c in df.columns:
            if c == 'isPartial':
                continue
            v = r[c]
            try:
                rec[str(c)] = int(v)
            except (ValueError, TypeError):
                rec[str(c)] = str(v)
        rows.append(rec)
    return rows

def avg(df):
    out = {}
    for c in df.columns:
        if c == 'isPartial':
            continue
        try:
            out[str(c)] = round(float(df[c].mean()), 1)
        except (ValueError, TypeError):
            pass
    return out

# ---- 1. 同量级对比批次 ----------------------------------------------------
print('[1] 同量级词语对比')
batches = {
    'cmp_duty_terms': ['standby generator', 'prime generator', 'continuous generator'],
    'cmp_selection': ['generator sizing', 'generator calculator', 'generator selection'],
    'cmp_pain': ['automatic transfer switch', 'wet stacking', 'load bank test'],
    'cmp_fuel': ['diesel generator', 'gas generator', 'silent generator'],
}
for name, kws in batches.items():
    try:
        df = tr.interest_over_time(kws, timeframe='today 12-m')
        save(name, {'keywords': kws, 'timeframe': 'today 12-m', 'geo': 'global',
                    'avg': avg(df), 'series': series(df)})
        print('   ', name, avg(df))
    except Exception as e:
        print(f'   ERROR {name}: {type(e).__name__}: {str(e)[:100]}')
    time.sleep(3)

# ---- 2. 地域分布（修正 region 解析）---------------------------------------
print('[2] 地域分布')
for kw in ['diesel generator', 'generator price', 'silent generator']:
    try:
        df = tr.interest_by_region([kw], timeframe='today 12-m', inc_low_vol=True)
        col = df.columns[0]
        # trendspy 有时把 region 放进 index，有时第 0 列；兼容两者
        reset = df.reset_index()
        region_col = 'index' if 'index' in reset.columns else reset.columns[0]
        val_col = col if col in reset.columns else reset.columns[1]
        regions = []
        for _, r in reset.iterrows():
            regions.append({'region': str(r[region_col]), 'interest': int(r[val_col])})
        regions.sort(key=lambda x: x['interest'], reverse=True)
        save(f'geo_{kw.replace(" ", "_")}', {'keyword': kw, 'timeframe': 'today 12-m',
                                              'top_regions': regions[:30]})
        print('   ', kw, 'top3:', [(r['region'], r['interest']) for r in regions[:3]])
    except Exception as e:
        print(f'   ERROR geo {kw}: {type(e).__name__}: {str(e)[:100]}')
    time.sleep(3)

# ---- 3. 相关查询词（配额敏感，慢速+重试）----------------------------------
print('[3] 相关查询词')
def get_related(kw, attempts=3):
    for i in range(attempts):
        try:
            return tr.related_queries(kw, timeframe='today 12-m'), None
        except Exception as e:
            if 'Quota' in type(e).__name__ and i < attempts - 1:
                time.sleep(20)
                continue
            return None, e
    return None, None

for kw in ['diesel generator', 'generator sizing', 'automatic transfer switch', 'standby generator']:
    res, err = get_related(kw)
    slug = kw.replace(' ', '_')
    if err:
        print(f'   SKIP related {kw}: {type(err).__name__}')
        continue
    data = {'keyword': kw, 'timeframe': 'today 12-m', 'top': [], 'rising': []}
    if isinstance(res, dict):
        for bucket in ('top', 'rising'):
            df = res.get(bucket)
            if df is None or not hasattr(df, 'columns'):
                continue
            qcol = 'query' if 'query' in df.columns else df.columns[0]
            vcol = 'value' if 'value' in df.columns else (df.columns[1] if len(df.columns) > 1 else df.columns[0])
            data[bucket] = [{str(qcol): str(r[qcol]), 'value': str(r[vcol])} for _, r in df.head(15).iterrows()]
    save(f'related_{slug}', data)
    print(f'   related {kw}: top={len(data["top"])} rising={len(data["rising"])}')
    time.sleep(8)

# ---- 4. 目标国单独走势（单词单国，避免归一化压扁）-------------------------
print('[4] 目标国单词走势')
for code, label in {'PK': 'Pakistan', 'TR': 'Turkey', 'ID': 'Indonesia', 'VN': 'Vietnam'}.items():
    try:
        df = tr.interest_over_time(['diesel generator'], timeframe='today 12-m', geo=code)
        save(f'country_{code}', {'geo': code, 'label': label, 'keyword': 'diesel generator',
                                 'avg': avg(df), 'series': series(df)})
        print('   ', label, avg(df))
    except Exception as e:
        print(f'   ERROR country {code}: {type(e).__name__}: {str(e)[:100]}')
    time.sleep(3)

# ---- 5. 5 年长周期 --------------------------------------------------------
print('[5] 5 年长周期')
try:
    df = tr.interest_over_time(['diesel generator', 'automatic transfer switch'], timeframe='today 5-y')
    save('longterm_5y', {'keywords': ['diesel generator', 'automatic transfer switch'],
                         'timeframe': 'today 5-y', 'avg': avg(df), 'series': series(df)})
    print('   ', avg(df))
except Exception as e:
    print(f'   ERROR longterm: {type(e).__name__}: {str(e)[:100]}')

print('\nDONE files:', len(list(OUT.glob('*.json'))))
