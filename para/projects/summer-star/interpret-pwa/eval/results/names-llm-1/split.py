"""시술명 LLM 채점 입력 만들기 — full-1(soniox · deepl · gpt) + full-2(soniox-3 · deepl-2 · deepl-3) 를 문장마다 한 항목으로.
이름 자리 = 기계 채점 names.items 중 「기준 없음」(겹침) 을 뺀 것. 쌍마다 3묶음."""
import json, glob, os
E = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
OUT = os.path.dirname(os.path.abspath(__file__))
SER = [('S1', 'full-1', 'soniox', 'Soniox 1차'), ('S3', 'full-2', 'soniox-3', 'Soniox 튜닝'), ('D1', 'full-1', 'deepl', 'DeepL 1차'),
       ('D2', 'full-2', 'deepl-2', 'DeepL 튜닝1'), ('D3', 'full-2', 'deepl-3', 'DeepL 튜닝2'), ('G1', 'full-1', 'gpt', 'GPT 1차')]
PAIRS = ['ko-zh', 'ko-zh-Hant', 'ko-yue', 'ko-ja', 'ko-en', 'ko-th', 'zh-ko', 'zh-Hant-ko', 'yue-ko', 'ja-ko', 'en-ko', 'th-ko']
LANG = {'ko': '한국어', 'zh': '중국어 간체(중국 본토)', 'zh-Hant': '중국어 번체(대만)', 'yue': '광둥어(홍콩, 번체)', 'ja': '일본어', 'en': '영어', 'th': '태국어'}
sheet, scores = {}, {}
for run in ('full-1', 'full-2'):
    for f in glob.glob(E + f'results/{run}/sheet/*.jsonl'):
        for l in open(f):
            r = json.loads(l); sheet[(run, r['pair'], r['sentence_id'])] = r
    for r in json.load(open(E + f'results/{run}/scores.json'))['rows']:
        scores[(run, r['pair'], r['sentence_id'], r['engine'])] = r
INSTR = open(os.path.join(OUT, 'instructions.md')).read()
total = 0
for pair in PAIRS:
    items = []
    keys = sorted({k[2] for k in sheet if k[0] == 'full-1' and k[1] == pair})
    for sid in keys:
        s1 = sheet[('full-1', pair, sid)]
        names, trans = None, {}
        for key, run, eng, label in SER:
            sc = scores.get((run, pair, sid, eng)) or {}
            c = (sheet.get((run, pair, sid)) or {}).get('engines', {}).get(eng) or {}
            if c.get('status') != 'ok':
                continue
            its = [it for it in (sc.get('names') or {}).get('items') or [] if it.get('result') != '기준 없음']
            if names is None and its:
                names = [{'name': it['name'], 'reference': it.get('expected') or []} for it in its]
            trans[key] = c.get('translation') or ''
        if not names or not trans:
            continue
        items.append({'sentence_id': sid, 'source_text': s1['source_text'], 'answer': s1['answer'], 'names': names, 'translations': trans})
    src, tgt = sheet[('full-1', pair, items[0]['sentence_id'])]['src'], sheet[('full-1', pair, items[0]['sentence_id'])]['tgt']
    n = len(items); cut = [0, n // 3, 2 * n // 3, n]
    for b in range(3):
        name = f'{pair}-{b + 1:03d}'
        part = items[cut[b]:cut[b + 1]]
        targets = [{'sentence_id': it['sentence_id'], 'setting': k, 'name': nm['name']} for it in part for k in it['translations'] for nm in it['names']]
        total += len(targets)
        json.dump({'batch': name, 'pair': pair, 'source_lang': src, 'target_lang': tgt, 'target_lang_name': LANG[tgt],
                   'settings': {k: l for k, _, _, l in SER}, 'items': part, 'targets': targets},
                  open(os.path.join(OUT, 'input', name + '.json'), 'w'), ensure_ascii=False, indent=1)
        md = INSTR.replace('{BATCH}', name).replace('{TARGET_LANG}', LANG[tgt]).replace('{IN}', os.path.join(OUT, 'input', name + '.json')).replace('{OUT}', os.path.join(OUT, 'output', name + '.json'))
        open(os.path.join(OUT, 'input', name + '.md'), 'w').write(md)
    print(pair, n, 'items')
print('targets', total)
