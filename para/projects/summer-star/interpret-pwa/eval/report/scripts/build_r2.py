"""full-1 + full-2 → 6탭(평가 결과 2) 데이터. 설정 6개: S1 S3 D1 D2 D3 G1"""
import json, glob, os, sys
E = '/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'r2data.json')
PAIRS = ['ko-zh', 'ko-zh-Hant', 'ko-yue', 'ko-ja', 'ko-en', 'ko-th', 'zh-ko', 'zh-Hant-ko', 'yue-ko', 'ja-ko', 'en-ko', 'th-ko']
SER = [('S1', 'full-1', 'soniox'), ('S3', 'full-2', 'soniox-3'), ('D1', 'full-1', 'deepl'),
       ('D2', 'full-2', 'deepl-2'), ('D3', 'full-2', 'deepl-3'), ('G1', 'full-1', 'gpt')]
split = json.load(open(E + 'data/split-1.json'))
SP = {s: 'select' for s in split['select']}
SP.update({s: 'check' for s in split['check']})

def load(run):
    sheet, scores = {}, {}
    for f in glob.glob(E + f'results/{run}/sheet/*.jsonl'):
        for l in open(f):
            r = json.loads(l); sheet[(r['pair'], r['sentence_id'])] = r
    for r in json.load(open(E + f'results/{run}/scores.json'))['rows']:
        scores[(r['pair'], r['sentence_id'], r['engine'])] = r
    usage = json.load(open(E + f'results/{run}/usage.json'))['pairs']
    return sheet, scores, usage

D = {run: load(run) for run in ('full-1', 'full-2')}
# Soniox 1차 회당 실제 = 쌍 실제 합 / 174
s1_actual = {p: ((D['full-1'][2].get(p) or {}).get('soniox') or {}).get('actual_cost_usd') for p in PAIRS}

NL = json.load(open('/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/results/names-llm-1/merged.json'))
rows = []
for (pair, sid), s in sorted(D['full-1'][0].items(), key=lambda k: (PAIRS.index(k[0][0]), k[0][1])):
    row = {'p': pair, 'd': s['direction'], 's': sid, 'sp': SP.get(sid), 'src': s['source_text'], 'ans': s['answer'], 'e': {}}
    for key, run, eng in SER:
        sheet, scores, usage = D[run]
        c = (sheet.get((pair, sid)) or {}).get('engines', {}).get(eng) or {}
        sc = scores.get((pair, sid, eng)) or {}
        st = c.get('status') or sc.get('status')
        o = {'st': st}
        if st == 'unsupported' or st is None:
            row['e'][key] = o; continue
        tr = c.get('translation') or ''
        o['t'] = tr
        o['empty'] = (st == 'ok' and not tr.strip())
        nm = sc.get('names') or {}; nu = sc.get('numbers') or {}; lat = sc.get('latency') or {}
        o['nm'] = [nm.get('correct', 0), nm.get('total', 0)]
        pass
        if nm.get('items'): o['ni'] = [[it.get('name'), it.get('result'), 1 if it.get('in_lexicon') else (0 if 'in_lexicon' in it else None)] for it in nm.get('items') or []]
        o['nu'] = [nu.get('correct', 0), nu.get('total', 0)]
        pass
        o['f'] = lat.get('first_ms') if not o['empty'] else None
        o['c'] = lat.get('final_ms') if not o['empty'] else None
        stg = lat.get('stages')
        if stg and not o['empty']:
            o['stg'] = [stg.get('recognize_ms'), stg.get('translate_ms')]
        cost = sc.get('cost') or {}
        if key == 'S1':
            a = s1_actual.get(pair); o['$'] = a / 174 if a else None
        elif key == 'G1':
            o['$'] = cost.get('estimated_usd')
        else:
            o['$'] = cost.get('actual_usd')
        for k, kk in (('m', 'meaning'), ('ng', 'negation'), ('om', 'omission'), ('ad', 'addition')):
            v = sc.get(kk) or {}
            o[k] = v.get('verdict'); o[k + 'r'] = v.get('reason')
            if v.get('where'): o[k + 'w'] = v.get('where')
        _nl = (NL.get(key) or {}).get(pair + '|' + sid)
        if _nl:
            o['nl'] = [sum(1 for x in _nl if x[1] == '맞음'), len(_nl)]
            o['nli'] = _nl
        row['e'][key] = o
    rows.append(row)

# DeepL 분 사용량(조건별로 못 나눔 — 실행 전체)
dmin = {run: sum(((v.get('deepl') or {}).get('minutes_delta') or 0) for v in D[run][2].values()) for run in D}
data = {'pairs': PAIRS, 'series': [k for k, _, _ in SER], 'rows': rows,
        'judged': {k: sum(1 for r in rows if (r['e'].get(k) or {}).get('m')) for k, _, _ in SER},
        'cells': {k: sum(1 for r in rows if (r['e'].get(k) or {}).get('st') == 'ok') for k, _, _ in SER},
        'deepl_minutes': dmin,
        'soniox_actual_total': {'full-1': sum(v for v in s1_actual.values() if v),
                                'full-2': sum(sum((x.get('cost_usd') or 0) for x in ((v.get('soniox-3') or {}).get('requests') or {}).values()) for v in D['full-2'][2].values())}}
json.dump(data, open(OUT, 'w'), ensure_ascii=False, separators=(',', ':'))
print('rows', len(rows), 'judged', data['judged'], 'cells', data['cells'], 'bytes', os.path.getsize(OUT), data['soniox_actual_total'], dmin)
