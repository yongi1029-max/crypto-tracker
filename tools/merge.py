#!/usr/bin/env python3
"""把當天擷取到的資料合併進 data.json。

用法：python3 -I tools/merge.py data.json input.json

input.json 每個鍵都可省略；省略的部分保留 data.json 的舊值（舊時間也保留）。
  candles : {"BTC": "Alpha Vantage DIGITAL_CURRENCY_DAILY 輸出檔路徑", ...}
            檔案可為 CSV 文字，或 {"result": "<csv>"} 的 JSON。
  histT   : 日線截至時間說明（有更新日線時必填；日線沒更新時也可只改這行說明）
  fx      : {"usdtwd": 32.9, "t": "...", "src": "Alpha Vantage"}
  global  : {"mcap":..,"vol":..,"btcDom":..,"ethDom":..,"src":..,"t":..}
  market  : {"rows": [[排名, 名稱, 代號, 價格, 24h成交量, 市值], ...]}
  fng     : {"now":..,"yday":..,"week":..,"month":..,"src":..,"t":..}
  deriv   : {"perp": {...}, "oi": {...}, "liq": {...}, "etf": {...}, "q4": {...}}（有給的子項整個取代）
  news    : {"t": "...", "items": [[日期, 媒體, 分類, 標題, 摘要, 連結], ...]}
  notes   : {"headline": "...", "market": NOTE, "deriv": NOTE, "week": NOTE}
            NOTE = {"title": "...", "lead": "...", "items": [["標籤", "內容"], ...], "foot": "..."}
"""
import csv, datetime as dt, io, json, sys


def fail(msg):
    print('錯誤：' + msg)
    sys.exit(1)


def read_candles(path):
    raw = open(path, encoding='utf-8').read().strip()
    if raw.startswith('{'):
        obj = json.loads(raw)
        if 'error' in obj:
            fail(f'{path} 是錯誤回應：{str(obj["error"])[:200]}')
        raw = obj.get('result') or obj.get('sample_data', '')  # 輸出太大時工具存成 preview 格式，sample_data 含近 2 年日線
        if not isinstance(raw, str):
            fail(f'{path} 不是 CSV 格式')
    rows = list(csv.DictReader(io.StringIO(raw)))
    if not rows or 'timestamp' not in rows[0]:
        fail(f'{path} 沒有日線資料')
    out = []
    for r in rows:
        try:
            o, h, l, c = (float(r[k]) for k in ('open', 'high', 'low', 'close'))
            v = float(r.get('volume') or 0)
        except (KeyError, ValueError):
            continue
        if c <= 0:
            continue
        out.append((r['timestamp'][:10], o, h, l, c, v))
    out.sort()
    return out


def g6(x):
    return float('%.6g' % x)


def merge_candles(coin, rows, sym):
    start = dt.date.fromisoformat(coin['start'])
    close = coin['close']
    ohlc = {r[0]: r for r in coin['ohlc']}
    added = 0
    for d, o, h, l, c, v in rows:
        i = (dt.date.fromisoformat(d) - start).days
        if i < 0:
            continue
        if i < len(close):
            close[i] = g6(c)
        elif i == len(close):
            close.append(g6(c)); added += 1
        else:
            fail(f'{sym} 日線缺 {coin["ohlc"][-1][0]} 之後的日期，無法接上 {d}')
        ohlc[d] = [d, g6(o), g6(h), g6(l), g6(c), round(v, 2)]
    coin['ohlc'] = [ohlc[k] for k in sorted(ohlc)][-800:]
    return added


def main():
    if len(sys.argv) != 3:
        fail('用法：merge.py data.json input.json')
    dpath, ipath = sys.argv[1], sys.argv[2]
    D = json.load(open(dpath, encoding='utf-8'))
    I = json.load(open(ipath, encoding='utf-8'))
    log = []

    if I.get('candles'):
        if not I.get('histT'):
            fail('更新日線時要給 histT')
        for sym, path in I['candles'].items():
            if sym not in D['coins']:
                fail(f'data.json 沒有 {sym}')
            n = merge_candles(D['coins'][sym], read_candles(path), sym)
            log.append(f'{sym} 日線到 {D["coins"][sym]["ohlc"][-1][0]}（新增 {n} 天）')
        D['histT'] = I['histT']
    elif I.get('histT'):
        D['histT'] = I['histT']; log.append('histT')

    for k in ('fx', 'global', 'fng'):
        if I.get(k):
            D[k].update(I[k]); log.append(k)

    if I.get('market'):
        rows = I['market']['rows']
        if len(rows) < 30:
            fail('市值表少於 30 列，不更新')
        cat = {m['s']: m['cat'] for m in D['market']}
        mk = []
        for r, n, s, p, v, m in rows:
            x = dict(r=r, n=n, s=s, p=p, v=v, m=m, cat=cat.get(s, '其他'))
            x['sup'] = round(m / p) if p else None
            mk.append(x)
        D['market'] = mk; log.append(f'market {len(mk)} 列')

    if I.get('deriv'):
        for k, v in I['deriv'].items():
            D['deriv'][k] = v; log.append('deriv.' + k)

    if I.get('news'):
        if len(I['news'].get('items', [])) < 5:
            fail('新聞少於 5 則，不更新')
        D['news'] = I['news']; log.append(f'news {len(I["news"]["items"])} 則')

    if I.get('notes'):
        D.setdefault('notes', {}).update(I['notes']); log.append('notes')

    json.dump(D, open(dpath, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('完成：' + '、'.join(log))


main()
