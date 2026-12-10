"""output/*.json 검사(targets 와 1:1) → merged.json {setting: {pair|sid: [[name, verdict, found, reason], ...]}}"""
import json, glob, os, collections
D = os.path.dirname(os.path.abspath(__file__))
out, bad, cnt = collections.defaultdict(dict), [], collections.Counter()
for f in sorted(glob.glob(D + '/input/*.json')):
    inp = json.load(open(f)); b = inp['batch']
    o = json.load(open(f'{D}/output/{b}.json'))
    tk = {(t['sentence_id'], t['setting'], t['name']) for t in inp['targets']}
    seen = {}
    for it in o['items']:
        k = (it['sentence_id'], it['setting'], it['name'])
        if k not in tk or k in seen or it.get('verdict') not in ('맞음', '틀림', '빠짐'):
            bad.append((b, k, it.get('verdict'))); continue
        seen[k] = it
    miss = tk - set(seen)
    if miss: bad.append((b, 'missing', len(miss)))
    order = {}
    for t in inp['targets']:
        it = seen.get((t['sentence_id'], t['setting'], t['name']))
        if not it: continue
        out[t['setting']].setdefault(f"{inp['pair']}|{t['sentence_id']}", []).append([t['name'], it['verdict'], it.get('found'), it.get('reason')])
        cnt[(t['setting'], it['verdict'])] += 1
json.dump(out, open(D + '/merged.json', 'w'), ensure_ascii=False)
print('bad', len(bad), bad[:5])
for s in ['S1', 'S3', 'D1', 'D2', 'D3', 'G1']:
    t = sum(v for (k, _), v in cnt.items() if k == s); print(s, t, round(cnt[(s, '맞음')] / t * 100, 1), cnt[(s, '틀림')], cnt[(s, '빠짐')])
