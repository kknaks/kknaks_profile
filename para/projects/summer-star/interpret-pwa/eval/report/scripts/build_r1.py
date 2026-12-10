"""full-1 결과 → 4탭(평가 결과 1) 데이터 JSON. 입력: results/full-1/{sheet,scores.json,usage.json}"""
import json, glob, os, statistics as st, sys
E = '/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/'
RUN = sys.argv[1] if len(sys.argv) > 1 else 'full-1'
R = E + 'results/' + RUN + '/'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r1data.json')

PAIRS = ['ko-zh', 'ko-zh-Hant', 'ko-yue', 'ko-ja', 'ko-en', 'ko-th', 'zh-ko', 'zh-Hant-ko', 'yue-ko', 'ja-ko', 'en-ko', 'th-ko']
ENG = ['soniox', 'gpt', 'deepl']

sheet = {}
for f in glob.glob(R + 'sheet/*.jsonl'):
    for l in open(f):
        r = json.loads(l)
        sheet[(r['pair'], r['sentence_id'])] = r
scores = {}
for r in json.load(open(R + 'scores.json'))['rows']:
    scores[(r['pair'], r['sentence_id'], r['engine'])] = r
usage = json.load(open(R + 'usage.json'))['pairs']


def vd(x):
    return (x or {}).get('verdict')


NL = json.load(open('/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/results/names-llm-1/merged.json'))
rows = []
name_fail = {}
for (pair, sid), s in sorted(sheet.items(), key=lambda k: (PAIRS.index(k[0][0]), k[0][1])):
    row = {'p': pair, 'd': s['direction'], 's': sid, 'src': s['source_text'], 'ans': s['answer'], 'e': {}}
    for e in ENG:
        c = s['engines'].get(e) or {}
        sc = scores.get((pair, sid, e)) or {}
        stt = c.get('status')
        tr = c.get('translation') or ''
        o = {'st': stt}
        if stt == 'unsupported':
            row['e'][e] = o
            continue
        o['t'] = tr
        o['empty'] = (stt == 'ok' and not tr.strip())
        nm = sc.get('names') or {}
        nu = sc.get('numbers') or {}
        lat = sc.get('latency') or {}
        o['nm'] = [nm.get('correct', 0), nm.get('total', 0), nm.get('excluded', 0) or nm.get('excluded_no_basis', 0) or 0]
        o['nmr'] = nm.get('reason')
        o['nu'] = [nu.get('correct', 0), nu.get('total', 0)]
        o['nur'] = nu.get('reason')
        o['f'] = lat.get('first_ms') if not o['empty'] else None
        o['c'] = lat.get('final_ms') if not o['empty'] else None
        o['$'] = (sc.get('cost') or {}).get('estimated_usd')
        o['sec'] = c.get('audio_sent_sec')
        for k, key in (('m', 'meaning'), ('ng', 'negation'), ('om', 'omission'), ('ad', 'addition')):
            v = sc.get(key) or {}
            o[k] = v.get('verdict')
            o[k + 'r'] = v.get('reason')
            if v.get('where'):
                o[k + 'w'] = v.get('where')
        hum = sc.get('human') or []
        if hum:
            o['h'] = hum
        _nl = (NL.get({'soniox':'S1','deepl':'D1','gpt':'G1'}[e]) or {}).get(pair + '|' + sid)
        if _nl:
            o['nl'] = [sum(1 for x in _nl if x[1] == '맞음'), len(_nl)]
            o['nli'] = _nl
        row['e'][e] = o
        for it in nm.get('items') or []:
            if it.get('result') in ('틀림', '빠짐'):
                nf = name_fail.setdefault(it['name'], {x: {'틀림': 0, '빠짐': 0} for x in ENG})
                nf[e][it['result']] += 1
    rows.append(row)

# 실제 비용 · 사용량
act = {e: {'usd': 0.0, 'minutes': 0, 'manual': None} for e in ENG}
for pair, v in usage.items():
    for e in ENG:
        x = v.get(e) or {}
        if x.get('actual_cost_usd') is not None:
            act[e]['usd'] += x['actual_cost_usd']
        if x.get('minutes_delta') is not None:
            act[e]['minutes'] += x['minutes_delta']
        if x.get('manual_actual_cost_usd') is not None:
            act[e]['manual'] = (act[e]['manual'] or 0) + x['manual_actual_cost_usd']

top = sorted(name_fail.items(), key=lambda kv: -sum(a['틀림'] + a['빠짐'] for a in kv[1].values()))[:20]
data = {'run': RUN, 'pairs': PAIRS, 'engines': ENG, 'rows': rows,
        'name_top': [{'name': n, **{e: v[e] for e in ENG}} for n, v in top],
        'actual': act,
        'judged': sum(1 for r in rows for e in ENG if (r['e'].get(e) or {}).get('m')),
        'cells': sum(1 for r in rows for e in ENG if (r['e'].get(e) or {}).get('st') == 'ok')}
json.dump(data, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
print('rows', len(rows), 'judged', data['judged'], '/', data['cells'], 'bytes', os.path.getsize(OUT))
