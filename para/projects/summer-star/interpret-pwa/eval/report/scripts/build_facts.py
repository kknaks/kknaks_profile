"""보고서 숫자 한 곳 — r1data.json(1차 3엔진) · r2data.json(설정 6개) → facts.json. 모든 그림 · 글은 이 파일 숫자만 쓴다."""
import json, os, statistics as st, collections
D = os.path.dirname(os.path.abspath(__file__))
r2 = json.load(open(D + '/r2data.json')); r1 = json.load(open(D + '/r1data.json'))
NM = {'S1': 'Soniox 1차', 'S3': 'Soniox 튜닝', 'D1': 'DeepL 1차', 'D2': 'DeepL 튜닝1', 'D3': 'DeepL 튜닝2', 'G1': 'GPT 1차'}
BASE = {'S3': 'S1', 'D2': 'D1', 'D3': 'D1'}
def q(a, p):
    a = sorted(a); k = (len(a) - 1) * p; f = int(k); return a[f] + (a[min(f + 1, len(a) - 1)] - a[f]) * (k - f)
def lat(a):
    if not a: return None
    a = [x / 1000 for x in a]
    return {k: round(v, 3) for k, v in dict(n=len(a), min=min(a), p25=q(a, .25), median=q(a, .5), mean=sum(a) / len(a), p75=q(a, .75), p90=q(a, .9), max=max(a)).items()}
def agg(k, f=lambda r: True):
    a = dict(cells=0, unsupported=0, empty=0, judged=0, meaning=collections.Counter(), nm=[0, 0], nl=[0, 0], nu=[0, 0], neg=0, om=0, ad=0, f=[], c=[], cost=[], rec=[], trn=[])
    for r in r2['rows']:
        if not f(r): continue
        c = r['e'].get(k) or {}
        if c.get('st') == 'unsupported': a['unsupported'] += 1; continue
        if c.get('st') != 'ok': continue
        a['cells'] += 1; a['empty'] += bool(c.get('empty'))
        if c.get('m'): a['judged'] += 1; a['meaning'][c['m']] += 1
        for key in ('nm', 'nu', 'nl'):
            if c.get(key): a[key][0] += c[key][0]; a[key][1] += c[key][1]
        a['neg'] += c.get('ng') == '있음'; a['om'] += c.get('om') == '있음'; a['ad'] += c.get('ad') == '있음'
        if c.get('f') is not None: a['f'].append(c['f'])
        if c.get('c') is not None: a['c'].append(c['c'])
        if c.get('$') is not None: a['cost'].append(c['$'])
        if c.get('stg'):
            if c['stg'][0] is not None: a['rec'].append(c['stg'][0])
            if c['stg'][1] is not None: a['trn'].append(c['stg'][1])
    r = lambda x: round(x, 4) if x is not None else None
    return {'cells': a['cells'], 'unsupported': a['unsupported'], 'empty': a['empty'], 'judged': a['judged'],
            'meaning': dict(a['meaning']), 'meaning_rate': r(a['meaning']['맞음'] / a['judged']) if a['judged'] else None,
            'names_machine': a['nm'], 'names_machine_rate': r(a['nm'][0] / a['nm'][1]) if a['nm'][1] else None,
            'names_llm': a['nl'], 'names_llm_rate': r(a['nl'][0] / a['nl'][1]) if a['nl'][1] else None,
            'numbers': a['nu'], 'numbers_rate': r(a['nu'][0] / a['nu'][1]) if a['nu'][1] else None,
            'negation': a['neg'], 'omission': a['om'], 'addition': a['ad'],
            'latency_first_s': lat(a['f']), 'latency_final_s': lat(a['c']),
            'cost_per_run_usd': r(sum(a['cost']) / len(a['cost'])) if a['cost'] else None,
            'deepl3_stage_recognize_s': lat(a['rec']), 'deepl3_stage_translate_s': lat(a['trn'])}
F = {'_doc': '보고서 숫자 정본. 생성: report/scripts/build_facts.py. split all = 174문장 · check = 확인하는 쪽 87(단어집 고를 때 안 본 문장 — 실제 개선 폭) · select = 고르는 쪽 87',
     'settings': NM, 'base': BASE, 'pairs': r2['pairs'], 'by_setting': {}, 'by_pair': {}, 'direction': {}}
for sp in ('all', 'check', 'select'):
    fs = (lambda r: True) if sp == 'all' else (lambda r, sp=sp: r['sp'] == sp)
    F['by_setting'][sp] = {k: agg(k, fs) for k in NM}
for p in r2['pairs']:
    F['by_pair'][p] = {k: {kk: v for kk, v in agg(k, lambda r, p=p: r['p'] == p).items() if kk in ('cells', 'unsupported', 'meaning_rate', 'names_machine_rate', 'names_llm_rate', 'numbers_rate', 'latency_final_s', 'latency_first_s')} for k in NM}
for d in ('ko→X', 'X→ko'):
    F['direction'][d] = {k: {kk: v for kk, v in agg(k, lambda r, d=d: r['d'] == d).items() if kk in ('meaning_rate', 'names_llm_rate', 'names_machine_rate', 'numbers_rate')} for k in NM}
# 이름별 1차 → 2차 (기계 채점 자리)
ch = {}
for k in ('S3', 'D2', 'D3'):
    up, down = collections.Counter(), collections.Counter()
    for r in r2['rows']:
        c2, c1 = r['e'].get(k) or {}, r['e'].get(BASE[k]) or {}
        if c2.get('st') != 'ok' or c1.get('st') != 'ok': continue
        m1 = {x[0]: x[1] for x in c1.get('ni') or []}
        for x in c2.get('ni') or []:
            w = m1.get(x[0])
            if w is None or '기준 없음' in (w, x[1]): continue
            if w == '맞음' and x[1] != '맞음': down[x[0]] += 1
            if w != '맞음' and x[1] == '맞음': up[x[0]] += 1
    ch[k] = {'improved_slots': sum(up.values()), 'regressed_slots': sum(down.values()), 'top_improved': up.most_common(15), 'top_regressed': down.most_common(15)}
F['name_changes'] = ch
F['name_top_missed_round1'] = r1['name_top']
F['cost_totals'] = {'soniox_actual_usd': r2['soniox_actual_total'], 'deepl_minutes': r2['deepl_minutes'], 'deepl_price_per_min': None, 'gpt_actual': None}
F['eval_set'] = {'sentences': 174, 'pairs': 12, 'languages': ['ko', 'zh', 'zh-Hant', 'yue', 'ja', 'en', 'th'], 'audio_files': 1218, 'names': 240,
                 'runs': {'full-1': '1차 · 사전 끔 · soniox/gpt/deepl · 6,264칸', 'full-2': '2차 · 튜닝 · soniox-3/deepl-2/deepl-3 · 6,264칸(정상 5,742 · 미지원 522)'},
                 'llm_judged': {'meaning_full1': 5916, 'meaning_full2': 5742, 'names_llm_slots': 17221}}
json.dump(F, open(D + '/../facts.json', 'w'), ensure_ascii=False, indent=1)
print('ok', os.path.getsize(D + '/../facts.json'))
