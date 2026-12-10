#!/usr/bin/env python3
"""ElevenLabs evaluation audio runner (Python stdlib + ffprobe).

From eval/:
  python3 audio/generate.py check
  python3 audio/generate.py account
  python3 audio/generate.py models
  python3 audio/generate.py voices
  python3 audio/generate.py plan                 # free, defaults to 21 pilot jobs
  python3 audio/generate.py generate --execute   # PAID; requires populated casting
  python3 audio/generate.py validate

Per-language workers (one language per worker, one state directory per worker):
  python3 audio/generate.py plan     --stage full --lang ja --state-dir /path/ja-state
  python3 audio/generate.py budget   --stage full --lang all --state-dir A --state-dir B   # free; reads account
  python3 audio/generate.py generate --stage full --lang ja --state-dir /path/ja-state \
                                     --credit-cap N --execute                              # PAID
  python3 audio/generate.py validate --stage full --lang ja --state-dir /path/ja-state
  python3 audio/generate.py reconcile --lang ja --state-dir /path/ja-state [--execute]   # history read-only
  python3 audio/generate.py merge    --state-dir A --state-dir B [--execute]             # coordinator

A worker never writes the global manifest.json/voice-config.json. It writes
<state-dir>/manifest-<lang>.json and may read <state-dir>/casting-<lang>.json,
which can only fill cast slots that are still empty in voice-config.json.
Audio is written to the usual eval path audio/<lang>/<id>.mp3. The coordinator
merges state directories into manifest.json (+ voice-config casting) with
`merge --execute` after all-or-nothing validation. A fixed per-language byte
lock on audio/.generate.lock stops two workers from generating the same
language, whatever their state directories; global writes (no --state-dir,
merge) lock every language.

Fill eval/.env locally, then populate voice-config.json from actual voice lookups.
Never paste keys into the CLI or commit them. Environment values take precedence.
Full generation requires pilot_approved=true in voice-config.json AFTER listening.
Only explicit 429 responses are automatically retried. Ambiguous paid failures
remain blocked in the manifest until their request/history is checked manually.
Existing files are reused only when both request fingerprint and SHA256 match.
Fixed seeds are best-effort; saved audio bytes, rather than regenerated audio,
are the stable evaluation fixture. Directions are audio tags, never spoken prose.
Provider age labels (young/middle_aged/old) are not exact 10-year age bands.
"""

import argparse
from collections import Counter
from contextlib import ExitStack, contextmanager
import copy
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, quote
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
EVAL = HERE.parent
LANGS = ('ko', 'zh', 'zh-Hant', 'yue', 'ja', 'en', 'th')
API = 'https://api.elevenlabs.io'
STATE_VERSION = 'audio-lang-manifest-1'
JOB_KEYS = ('sentence_id', 'lang', 'path', 'reference_text', 'tts_text', 'voice_id', 'model', 'settings')
IDENTITY_KEYS = ('sentence_id', 'lang', 'path', 'request_sha256', 'status', 'sha256')
RECONCILE_DELAYS = (5, 20, 60)  # history/account usage can lag behind generation


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True).encode())


def now():
    return datetime.now(timezone.utc).isoformat()


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def save(path, value):
    tmp = path.with_name(path.name + '.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    tmp.replace(path)


def selected_langs(lang):
    require(lang == 'all' or lang in LANGS, f'알 수 없는 언어: {lang}')
    return LANGS if lang == 'all' else (lang,)


def load_env():
    path = EVAL / '.env'
    if path.exists():
        for line in path.read_text(encoding='utf-8').splitlines():
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            key, sep, value = line.partition('=')
            # 필요한 키(ELEVENLABS_API_KEY)만 읽고 다른 키(평가 엔진 키 등)는 무시한다 — 값은 읽지도 환경에 넣지도 않는다
            if not sep or key.strip() != 'ELEVENLABS_API_KEY':
                continue
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            os.environ.setdefault(key.strip(), value)
    key = os.environ.get('ELEVENLABS_API_KEY', '').strip()
    require(bool(key), 'eval/.env의 ELEVENLABS_API_KEY를 채우거나 환경변수를 설정하세요.')
    return key


def request(path, body=None):
    key = load_env()
    headers = {'xi-api-key': key, 'Content-Type': 'application/json'}
    payload = None if body is None else json.dumps(body, ensure_ascii=False).encode()
    for attempt in range(3):
        try:
            with urlopen(Request(API + path, data=payload, headers=headers), timeout=120) as response:
                return response.read(), dict(response.headers.items())
        except HTTPError as exc:
            # No response body is logged: it can contain request or account data.
            code = exc.code
            delay = exc.headers.get('Retry-After', '')
            exc.close()
            # 429 = rejected before generation, so a retry cannot double-bill.
            # 5xx/timeouts are ambiguous and are never replayed here.
            if code == 429 and attempt < 2:
                time.sleep(min(30, float(delay)) if delay.isdigit() else 2 ** (attempt + 1))
                continue
            raise RuntimeError(f'ElevenLabs HTTP {code}; response body omitted') from None
        except (URLError, TimeoutError, OSError):
            raise RuntimeError('ElevenLabs network/read failure; paid request may have completed. Check history before retrying.') from None


def api_json(path):
    return json.loads(request(path)[0])


def inputs():
    names = ('ko-sentences.json', 'ko-directions.json', 'ko-translations.json')
    hashes = {name: digest((EVAL / 'data' / name).read_bytes()) for name in names}
    source, directions, translations = [read(EVAL / 'data' / name) for name in names]
    sentences = source['sentences']
    rows = directions['directions']
    translated = translations['translations']
    ids = [s['id'] for s in sentences]
    require(len(ids) == len(set(ids)) == 174, '원문 ID는 중복 없이 174개여야 합니다.')
    require([r['sentence_id'] for r in rows] == ids, '디렉션 순서/ID가 원문과 다릅니다.')
    require(len({r['id'] for r in rows}) == 174, '디렉션 ID가 중복됐습니다.')
    require(len(translated) == 174 and {r['sentence_id'] for r in translated} == set(ids), '번역 ID 누락/중복이 있습니다.')
    translations_by_id = {r['sentence_id']: r for r in translated}
    for s, d in zip(sentences, rows):
        sid = s['id']
        require(d['speaker'] == s['side'], f'{sid}: 화자 불일치')
        require(re.fullmatch(r'[여남] [2345]0대', d['voice']) is not None, f'{sid}: voice 형식 확인 필요')
        require(d['speed'] in ('느림', '보통', '빠름'), f'{sid}: speed 확인 필요')
        text = s['text']
        for rule in d['reading']:
            require(rule['from'] in text and bool(rule['to']), f'{sid}: reading 원문/발음 불일치')
            text = text.replace(rule['from'], rule['to'])
        require(text == d['spoken_text'], f'{sid}: spoken_text 불일치')
        for lang in LANGS[1:]:
            require(isinstance(translations_by_id[sid].get(lang), str) and bool(translations_by_id[sid][lang].strip()), f'{sid}/{lang}: 번역 누락')
        thai = translations_by_id[sid]['th']
        if d['voice'].startswith('남'):
            require(not re.search(r'ค่ะ|คะ', thai), f'{sid}: 남성 배역/태국어 여성 종결어 확인 필요')
        else:
            require('ครับ' not in thai, f'{sid}: 여성 배역/태국어 남성 종결어 확인 필요')
    return sentences, rows, translations_by_id, hashes


# ---------------------------------------------------------------- casting overlays

def load_overlay(state_dir, lang):
    """<state-dir>/casting-<lang>.json: {"lang": .., "casting": {slot: cast}}; optional."""
    path = Path(state_dir) / f'casting-{lang}.json'
    if not path.exists():
        return {}
    value = read(path)
    require(value.get('lang') == lang and isinstance(value.get('casting'), dict), f'{path.name}: lang/casting 형식 오류')
    return value['casting']


def apply_overlay(config, lang, overlay, source='overlay'):
    """Fill only EMPTY voice-config slots; an assigned slot (e.g. pilot) must stay identical."""
    base = config['casting'][lang]
    for slot, cast in overlay.items():
        require(slot in base, f'{source}: {lang}/{slot} 는 voice-config에 없는 배역 칸입니다.')
        require(isinstance(cast, dict) and 'voice_id' in cast and 'verified' in cast, f'{source}: {lang}/{slot} 형식 오류')
        if base[slot].get('voice_id'):
            require(cast == base[slot], f'{source}: {lang}/{slot} 는 이미 배정된 칸(시범 포함)이라 바꿀 수 없습니다.')
        else:
            base[slot] = cast
    return config


def load_config(langs=LANGS, state_dir=None):
    config = read(HERE / 'voice-config.json')
    if state_dir is not None:
        for lang in langs:
            apply_overlay(config, lang, load_overlay(state_dir, lang), f'{state_dir}/casting-{lang}.json')
    return config


def check_distinct_roles(config, langs):
    for lang in langs:
        cast = config['casting'][lang]
        staff = {v['voice_id'] for k, v in cast.items() if k.startswith('staff|') and v['voice_id']}
        customer = {v['voice_id'] for k, v in cast.items() if k.startswith('customer|') and v['voice_id']}
        require(not staff & customer, f'{lang}: 직원과 고객에게 같은 목소리를 배정했습니다.')


# ---------------------------------------------------------------- jobs

def build_jobs(stage, langs=None, config=None):
    """build_jobs('pilot'|'full') keeps its old meaning (all 7 languages)."""
    langs = LANGS if langs is None else tuple(langs)
    require(set(langs) <= set(LANGS) and langs, '언어 선택 오류')
    sentences, rows, translated, hashes = inputs()
    config = read(HERE / 'voice-config.json') if config is None else config
    require(config['input_sha256'] == hashes, '입력 해시가 설정 당시와 다릅니다. 검토 후 설정을 갱신하세요.')
    require(config['model'] == 'eleven_v4', '현재 runner는 eleven_v4 설정만 지원합니다.')
    selected = set(config['pilot_sentence_ids']) if stage == 'pilot' else {s['id'] for s in sentences}
    require(len(selected) == (3 if stage == 'pilot' else 174), '시범은 서로 다른 3문장이어야 합니다.')
    require(selected <= {s['id'] for s in sentences}, '없는 시범 문장 ID입니다.')
    jobs = []
    for s, d in zip(sentences, rows):
        if s['id'] not in selected:
            continue
        for lang in LANGS:
            if lang not in langs:
                continue
            reference = s['text'] if lang == 'ko' else translated[s['id']][lang]
            text = d['spoken_text'] if lang == 'ko' else reference
            for rule in config['pronunciation_overrides'].get(lang, []):
                if rule.get('sentence_id') in (None, s['id']):
                    text = text.replace(rule['from'], rule['to'])
            tags = config['style_tags'][d['style']] + config['speed_tags'][d['speed']]
            tts_text = ' '.join([*tags, text])
            cast_key = f"{d['speaker']}|{d['voice']}"
            cast = config['casting'][lang][cast_key]
            seed = int(digest(f"tongky-1|{lang}|{s['id']}".encode())[:8], 16)
            settings = {
                'voice_settings': config['voice_settings'], 'seed': seed,
                'language_code': config['languages'][lang]['api_language_code'],
                'apply_text_normalization': config['normalization'][lang],
                'output_format': config['output_format'],
                'direction': {'speaker': d['speaker'], 'voice': d['voice'], 'style': d['style'], 'speed': d['speed'], 'audio_tags': tags},
            }
            job = {
                'sentence_id': s['id'], 'lang': lang, 'path': f"audio/{lang}/{s['id']}.mp3",
                'reference_text': reference, 'tts_text': tts_text,
                'voice_id': cast['voice_id'], 'model': config['model'], 'settings': settings,
            }
            # Fingerprint covers exactly the fields above; '_' fields are never fingerprinted.
            job['request_sha256'] = fingerprint(job)
            job['_casting_verified'] = cast['verified']
            job['_cast_slot'] = cast_key
            job['_voice_credit_rate'] = cast.get('voice_credit_rate')
            jobs.append(job)
    return config, jobs, hashes


def key_of(item):
    return (item['lang'], item['sentence_id'])


# ---------------------------------------------------------------- manifests

def manifest(hashes):
    path = HERE / 'manifest.json'
    value = read(path) if path.exists() else {'version': 'audio-manifest-1', 'input_sha256': hashes, 'files': [], 'runs': []}
    require(value['input_sha256'] == hashes, 'manifest의 원문 해시가 다릅니다.')
    keys = [key_of(r) for r in value['files']]
    require(len(keys) == len(set(keys)), 'manifest 파일 키가 중복됐습니다.')
    return value


def state_path(state_dir, lang):
    return Path(state_dir) / f'manifest-{lang}.json'


def state_manifest(state_dir, lang, hashes):
    path = state_path(state_dir, lang)
    if not path.exists():
        return {'version': STATE_VERSION, 'lang': lang, 'input_sha256': hashes, 'files': [], 'runs': []}
    value = read(path)
    require(value.get('version') == STATE_VERSION and value.get('lang') == lang, f'{path}: 언어별 manifest 형식/언어 불일치')
    require(value['input_sha256'] == hashes, f'{path}: 원문 해시가 다릅니다.')
    keys = [key_of(r) for r in value['files']]
    require(len(keys) == len(set(keys)), f'{path}: 파일 키 중복')
    for r in value['files']:
        require(r['lang'] == lang and r['path'] == f"audio/{lang}/{r['sentence_id']}.mp3", f'{path}: 다른 언어 기록 혼입 ({r["lang"]}/{r["sentence_id"]})')
    return value


def state_dirs_by_lang(state_dirs):
    found = {}
    for sd in state_dirs or []:
        sd = Path(sd)
        require(sd.is_dir(), f'{sd}: state-dir 이 없습니다.')
        for lang in LANGS:
            if state_path(sd, lang).exists() or (sd / f'casting-{lang}.json').exists():
                found.setdefault(lang, []).append(sd)
    return found


class Records:
    """Global manifest (read) + one language state manifest (read/write)."""

    def __init__(self, global_value, state_value=None):
        self.globals = {key_of(r): r for r in global_value['files']}
        self.state = state_value
        self.states = {key_of(r): r for r in state_value['files']} if state_value else {}

    def get(self, key):
        g, s = self.globals.get(key), self.states.get(key)
        if g is not None and s is not None:
            require(same_identity(g, s), f'{key}: 전역 manifest 와 언어별 manifest 기록이 다릅니다.')
        return s if s is not None else g


def same_identity(a, b):
    return all(a.get(k) == b.get(k) for k in IDENTITY_KEYS)


# ---------------------------------------------------------------- locks

@contextmanager
def locked(langs, state_dir=None):
    """Fixed byte-range lock per language on audio/.generate.lock.

    Byte 1+i belongs to LANGS[i]; the whole-file lock (all languages) is taken by
    global writers (no --state-dir, merge). Different state dirs cannot generate
    the same language at once. POSIX record locks are per process.
    """
    import fcntl
    path = HERE / '.generate.lock'
    with ExitStack() as stack:
        handle = stack.enter_context(path.open('a'))
        ranges = [(0, 0)] if state_dir is None else [(1, 1 + LANGS.index(lang)) for lang in langs]
        try:
            for length, start in ranges:
                fcntl.lockf(handle, fcntl.LOCK_EX | fcntl.LOCK_NB, length, start)
        except OSError:
            raise ValueError(f'같은 언어({",".join(langs)}) 또는 전역 쓰기 프로세스가 실행 중입니다.') from None
        if state_dir is not None:
            Path(state_dir).mkdir(parents=True, exist_ok=True)
            for lang in langs:
                own = stack.enter_context((Path(state_dir) / f'{lang}.lock').open('a'))
                try:
                    fcntl.flock(own, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except OSError:
                    raise ValueError(f'{state_dir}: 이 state-dir 의 {lang} 작업이 실행 중입니다.') from None
        try:
            yield
        finally:
            fcntl.lockf(handle, fcntl.LOCK_UN, 0, 0)


# ---------------------------------------------------------------- verification

def duration(path):
    require(bool(shutil.which('ffprobe')), 'ffprobe가 필요합니다. macOS: brew install ffmpeg')
    result = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=noprint_wrappers=1:nokey=1', str(path)], capture_output=True, text=True)
    require(result.returncode == 0, f'오디오 디코딩 실패: {path.name}')
    seconds = float(result.stdout.strip())
    require(math.isfinite(seconds) and seconds > 0, f'오디오 길이 오류: {path.name}')
    return seconds


def verify_existing(job, record):
    path = EVAL / job['path']
    if not path.exists() and record is None:
        return False
    require(record is not None, f"{job['path']}: manifest 없는 기존 파일; 확인 후 복구하세요.")
    require(record.get('status') == 'complete', f"{job['path']}: {record.get('status')}; 자동 재과금하지 않습니다. 생성 이력을 확인하세요.")
    require(record['request_sha256'] == job['request_sha256'], f"{job['path']}: 기존 생성 설정과 다릅니다.")
    require(path.exists() and digest(path.read_bytes()) == record['sha256'], f"{job['path']}: 파일 누락/해시 불일치; 자동 재생성하지 않습니다.")
    return True


def require_pilot_complete(records):
    """Global pilot gate: all 21 approved pilot files (every language) must still match."""
    _, pilot_jobs, _ = build_jobs('pilot')
    require(all(verify_existing(j, records(key_of(j))) for j in pilot_jobs), '시범 21개 완료 후 전체를 생성하세요.')


# ---------------------------------------------------------------- budget

def credit_rate(job, config):
    rate = job.get('_voice_credit_rate')
    return float(rate) if isinstance(rate, (int, float)) and rate > 0 else float(config['estimated_credits_per_character'])


def estimate(jobs, config):
    """Pre-run credit estimates.

    gate: len(tts_text) x the cast voice's voice_credit_rate (account metadata);
          unknown rates fall back to estimated_credits_per_character. Used for quota.
    legacy: len(tts_text) x estimated_credits_per_character (old flat max rate).
    """
    chars = sum(len(j['tts_text']) for j in jobs)
    return {
        'jobs': len(jobs), 'tts_characters': chars,
        'gate_credits': math.ceil(sum(len(j['tts_text']) * credit_rate(j, config) for j in jobs)),
        'legacy_flat_credits': math.ceil(chars * config['estimated_credits_per_character']),
        'jobs_without_voice_rate': sum(not isinstance(j.get('_voice_credit_rate'), (int, float)) for j in jobs),
    }


def observed_ratio(global_value, config):
    """History credits / gate estimate over completed records that have history usage."""
    _, jobs, _ = build_jobs('full', config=config)
    by_key = {key_of(j): j for j in jobs}
    used = [r for r in global_value['files'] if r.get('status') == 'complete' and isinstance(r.get('credits_reported_by_history'), (int, float)) and key_of(r) in by_key]
    gate = sum(len(r['tts_text']) * credit_rate(by_key[key_of(r)], config) for r in used)
    credits = sum(r['credits_reported_by_history'] for r in used)
    chars = sum(len(r['tts_text']) for r in used)
    return {
        'files': len(used), 'tts_characters': chars, 'history_credits': credits,
        'credits_per_tts_character': round(credits / chars, 4) if chars else None,
        'credits_per_gate_credit': round(credits / gate, 4) if gate else None,
    }


def account_remaining():
    sub = api_json('/v1/user/subscription')
    return sub, sub['character_limit'] - sub['character_count']


# ---------------------------------------------------------------- history

def history_items(request_ids, since_unix, max_pages=20):
    """Read-only /v1/history scan; returns {request_id: item} plus every scanned item."""
    found, scanned, after = {}, [], None
    for _ in range(max_pages):
        query = {'page_size': 1000, 'date_after_unix': max(0, int(since_unix))}
        if after:
            query['start_after_history_item_id'] = after
        page = api_json('/v1/history?' + urlencode(query))
        for item in page.get('history', []):
            scanned.append(item)
            if item.get('request_id') in request_ids:
                found[item['request_id']] = item
        after = page.get('last_history_item_id')
        if not page.get('has_more') or not after or set(request_ids) <= set(found):
            break
    return found, scanned


def item_credits(item):
    a, b = item.get('character_count_change_from'), item.get('character_count_change_to')
    return b - a if isinstance(a, int) and isinstance(b, int) else None


def item_matches(item, record):
    """Candidate test for ambiguous requests: history text may be null; dialogue may carry it."""
    pairs = [(item.get('voice_id'), item.get('text') or '')]
    pairs += [(d.get('voice_id'), d.get('text') or '') for d in item.get('dialogue') or []]
    return any(v == record['voice_id'] and t == record['tts_text'] for v, t in pairs)


def unix(iso):
    return datetime.fromisoformat(iso).timestamp()


def reconcile_records(value, apply):
    """Attach request-linked history credits; list history candidates for non-complete records."""
    todo = [r for r in value['files'] if r.get('status') == 'complete' and r.get('request_id') and 'credits_reported_by_history' not in r]
    review = [r for r in value['files'] if r.get('status') != 'complete']
    if not todo and not review:
        return {'filled': 0, 'missing': [], 'candidates': {}}
    since = min(unix(r['created_at']) for r in todo + review) - 120
    found, scanned = history_items({r['request_id'] for r in todo}, since)
    filled, missing = 0, []
    for r in todo:
        item = found.get(r['request_id'])
        credits = item_credits(item) if item else None
        if credits is None:
            missing.append(f"{r['lang']}/{r['sentence_id']}")
        elif apply:
            r.update(credits_reported_by_history=credits, history_item_id=item.get('history_item_id'))
            filled += 1
        else:
            filled += 1
    candidates = {}
    for r in review:
        hits = [i for i in scanned if item_matches(i, r) and (i.get('date_unix') or 0) >= unix(r['created_at']) - 5]
        candidates[f"{r['lang']}/{r['sentence_id']}"] = [
            {'history_item_id': i.get('history_item_id'), 'request_id': i.get('request_id'), 'date_unix': i.get('date_unix'), 'state': i.get('state'), 'credits': item_credits(i)}
            for i in hits]
    if apply:
        for run in value['runs']:
            if run.get('run_id'):
                mine = [r for r in value['files'] if r.get('run_id') == run['run_id'] and r.get('status') == 'complete']
                run['credits_reported_by_history'] = sum(r.get('credits_reported_by_history', 0) for r in mine)
                run['files_without_history_usage'] = sum('credits_reported_by_history' not in r for r in mine)
                run['usage_reconciled_at'] = now()
    return {'filled': filled, 'missing': missing, 'candidates': candidates}


# ---------------------------------------------------------------- commands

def summary(jobs):
    return {
        'jobs': len(jobs), 'by_language': dict(Counter(j['lang'] for j in jobs)),
        'tts_characters': sum(len(j['tts_text']) for j in jobs),
        'unassigned_or_unverified': sum(not j['voice_id'] or not j['_casting_verified'] for j in jobs),
        'paths': [j['path'] for j in jobs] if len(jobs) <= 21 else [],
    }


def open_records(hashes, langs, state_dir):
    value = manifest(hashes)
    state = state_manifest(state_dir, langs[0], hashes) if state_dir is not None else None
    return value, state, Records(value, state)


def pending_jobs(jobs, records):
    return [j for j in jobs if not verify_existing(j, records.get(key_of(j)))]


def generate(stage, execute, lang='all', state_dir=None, credit_cap=None):
    langs = selected_langs(lang)
    require(state_dir is None or len(langs) == 1, '--state-dir 는 언어 하나(--lang X)와 함께 씁니다.')
    config = load_config(langs, state_dir)
    config, jobs, hashes = build_jobs(stage, langs, config)
    print(json.dumps({**summary(jobs), 'estimate_all_selected': estimate(jobs, config)}, ensure_ascii=False, indent=2))
    if not execute:
        value, state, records = open_records(hashes, langs, state_dir)
        pending = pending_jobs(jobs, records)
        print(json.dumps({'reused': len(jobs) - len(pending), 'pending_estimate': estimate(pending, config)}, ensure_ascii=False, indent=2))
        print('DRY RUN: 유료 생성 없음. 실행하려면 --execute를 추가하세요.')
        return
    require(config['casting_ready'], 'voice-config.json의 실제 목소리 배정을 먼저 완료하세요.')
    require(stage != 'full' or config['pilot_approved'], '시범 청취 승인 후 pilot_approved를 true로 설정하세요.')
    require(state_dir is None or credit_cap is not None, '언어별 실행은 코디가 budget 으로 나눈 --credit-cap 이 필요합니다(계정 잔여 중복 예약 방지).')
    check_distinct_roles(config, langs)  # only the languages in this run
    require(bool(shutil.which('ffprobe')), 'ffprobe가 필요합니다.')
    load_env()
    with locked(langs, state_dir):
        value, state, records = open_records(hashes, langs, state_dir)
        target, target_path = (state, state_path(state_dir, langs[0])) if state is not None else (value, HERE / 'manifest.json')
        if stage == 'full':
            require_pilot_complete(records.get)
        pending = pending_jobs(jobs, records)
        if not pending:
            print('모든 파일이 기존 manifest/해시와 일치합니다. 생성 0개.')
            return
        # Only the casting slots this run actually uses must be assigned and verified.
        require(all(j['voice_id'] and j['_casting_verified'] for j in pending), '실행 범위에 미배정/미검증 목소리가 있습니다.')
        # Subscription snapshots are account-wide; concurrent use can affect delta.
        before, remaining = account_remaining()
        planned = estimate(pending, config)
        estimated = planned['gate_credits']
        require(remaining >= estimated, f'크레딧 부족: 잔여 {remaining}, 목소리 요율 기준 추정 {estimated}. 현재 단가/구독을 확인하세요.')
        require(credit_cap is None or estimated <= credit_cap, f'배정 예산 초과: --credit-cap {credit_cap}, 추정 {estimated}.')
        available = api_json('/v1/models')
        model = next((m for m in available if m['model_id'] == config['model']), None)
        require(model is not None and model.get('can_do_text_to_speech'), '계정에서 선택한 TTS 모델을 사용할 수 없습니다.')
        supported = {x['language_id'] for x in model.get('languages', [])}
        require({j['settings']['language_code'] for j in pending} <= supported, '모델의 실제 지원 언어 목록이 설정과 다릅니다.')
        run_id = fingerprint({'langs': langs, 'stage': stage, 'started': now(), 'pid': os.getpid()})[:16]
        run = {'run_id': run_id, 'stage': stage, 'langs': list(langs), 'state_dir': str(state_dir) if state_dir else None,
               'started_at': now(), 'characters_before': before['character_count'], 'planned_jobs': len(pending),
               'estimated_credits': estimated, 'legacy_flat_estimate': planned['legacy_flat_credits'], 'credit_cap': credit_cap}
        target['runs'].append(run)
        save(target_path, target)
        for job in pending:
            require(inputs()[3] == hashes, '생성 중 입력 파일이 변경됐습니다.')
            record = {k: v for k, v in job.items() if not k.startswith('_')}
            record.update(status='requesting', created_at=now(), run_id=run_id)
            target['files'].append(record)
            save(target_path, target)  # Durable marker BEFORE any paid request.
            path = EVAL / job['path']
            path.parent.mkdir(parents=True, exist_ok=True)
            settings = job['settings']
            body = {k: settings[k] for k in ('voice_settings', 'seed', 'language_code', 'apply_text_normalization')}
            body.update(text=job['tts_text'], model_id=job['model'])
            try:
                audio, headers = request('/v1/text-to-speech/' + quote(job['voice_id'], safe='') + '?' + urlencode({'output_format': settings['output_format']}), body)
                part = path.with_name(path.name + '.part')
                part.write_bytes(audio)
                seconds = duration(part)
                part.replace(path)
                lower = {k.lower(): v for k, v in headers.items()}
                record.update(status='complete', duration_sec=seconds, sha256=digest(audio), request_id=lower.get('request-id'), characters_reported=lower.get('x-character-count'))
                print(f"OK {job['path']} ({seconds:.2f}s)")
            except (RuntimeError, ValueError):
                # Be conservative even for non-billable errors; never blindly replay a POST.
                record.update(status='needs_review', error='Request or audio verification failed; inspect provider history before retry.')
                print(f"FAILED {job['path']}: needs_review")
            save(target_path, target)
            if record['status'] != 'complete':
                break
        require(inputs()[3] == hashes, '생성 중 입력 파일이 변경됐습니다.')
        try:
            after = api_json('/v1/user/subscription')
            run.update(characters_after=after['character_count'], account_usage_delta=after['character_count'] - before['character_count'])
        except RuntimeError:
            run['usage_after_unavailable'] = True
        # Account snapshots lag; request-linked history is the per-request cost source.
        for delay in RECONCILE_DELAYS:
            time.sleep(delay)
            try:
                result = reconcile_records(target, apply=True)
            except (RuntimeError, ValueError, KeyError):
                result = None
            if result is not None and not result['missing']:
                break
        run['history_missing_after_retries'] = None if result is None else len(result['missing'])
        run['usage_note'] = 'account_usage_delta is an immediate account-wide snapshot and may lag or include concurrent use; credits_reported_by_history is request-linked.'
        run['finished_at'] = now()
        save(target_path, target)
        print('시범 단계 종료. 청취 승인 전에는 전체 생성하지 마세요.' if stage == 'pilot' else '전체 생성 실행 종료.')
        require(all(r.get('status') == 'complete' for r in target['files']), '확인이 필요한 실패가 manifest에 있습니다.')


def budget(stage, lang, state_dirs, offline=False):
    """Free pre-run split: pending per language across the global manifest and worker state dirs."""
    langs = selected_langs(lang)
    by_lang = state_dirs_by_lang(state_dirs)
    config = read(HERE / 'voice-config.json')
    for l in langs:
        for sd in by_lang.get(l, []):
            apply_overlay(config, l, load_overlay(sd, l), f'{sd}/casting-{l}.json')
    _, jobs, hashes = build_jobs(stage, langs, config)
    value = manifest(hashes)
    rows, total = {}, []
    for l in langs:
        states = [state_manifest(sd, l, hashes) for sd in by_lang.get(l, [])]
        require(len(states) <= 1, f'{l}: state-dir 이 둘 이상입니다. 언어당 하나만 지정하세요.')
        records = Records(value, states[0] if states else None)
        mine = [j for j in jobs if j['lang'] == l]
        pending, blocked = [], []
        for j in mine:
            try:
                if not verify_existing(j, records.get(key_of(j))):
                    pending.append(j)
            except ValueError:
                blocked.append(j['path'])  # needs_review / hash mismatch: never auto-billed
        rows[l] = {**estimate(pending, config), 'reused': len(mine) - len(pending) - len(blocked), 'blocked': blocked,
                   'unassigned_or_unverified_pending': sum(not j['voice_id'] or not j['_casting_verified'] for j in pending)}
        total += pending
    report = {'stage': stage, 'by_language': rows, 'total': estimate(total, config), 'observed_pilot': observed_ratio(value, config)}
    ratio = report['observed_pilot']['credits_per_gate_credit']
    report['total']['observed_projection_credits'] = math.ceil(report['total']['gate_credits'] * ratio) if ratio else None
    if not offline:
        sub, remaining = account_remaining()
        report['account'] = {k: sub.get(k) for k in ('tier', 'character_count', 'character_limit', 'next_character_count_reset_unix', 'can_extend_character_limit')}
        report['account']['remaining'] = remaining
        report['fits_gate'] = report['total']['gate_credits'] <= remaining
        report['fits_observed_projection'] = (report['total']['observed_projection_credits'] or 0) <= remaining
        report['suggested_credit_caps'] = {l: r['gate_credits'] for l, r in rows.items()} if report['fits_gate'] else None
        report['shortfall_gate'] = max(0, report['total']['gate_credits'] - remaining)
    report['notes'] = [
        'gate_credits = tts chars x cast voice_credit_rate (unknown rate -> estimated_credits_per_character); runner quota gate.',
        'observed_projection uses pilot request-linked history credits; it is not a guarantee for other voices/texts.',
        'Give each worker its own --credit-cap; the sum of caps must not exceed the account remaining.',
    ]
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return report


def merge(state_dirs, execute):
    """All-or-nothing merge of worker state dirs into manifest.json (+ voice-config casting)."""
    require(bool(state_dirs), 'merge 에는 --state-dir 가 하나 이상 필요합니다.')
    by_lang = state_dirs_by_lang(state_dirs)
    require(bool(by_lang), '합칠 manifest-<lang>.json / casting-<lang>.json 이 없습니다.')
    with locked(LANGS):  # whole-file lock: fails while any language worker is running
        config_path = HERE / 'voice-config.json'
        config = read(config_path)
        merged_config = copy.deepcopy(config)
        for lang, dirs in by_lang.items():
            for sd in dirs:
                apply_overlay(merged_config, lang, load_overlay(sd, lang), f'{sd}/casting-{lang}.json')
        check_distinct_roles(merged_config, list(by_lang))
        _, all_jobs, hashes = build_jobs('full', config=merged_config)
        job_by_key = {key_of(j): j for j in all_jobs}
        value = manifest(hashes)
        current = {key_of(r): r for r in value['files']}
        incoming, enrich, skipped, runs = {}, [], 0, []
        known_runs = {r.get('run_id') for r in value['runs'] if r.get('run_id')}
        for lang, dirs in by_lang.items():
            for sd in dirs:
                state = state_manifest(sd, lang, hashes)
                for r in state['files']:
                    key = key_of(r)
                    where = f'{sd}/manifest-{lang}.json {lang}/{r["sentence_id"]}'
                    require(key in job_by_key, f'{where}: 현재 입력에 없는 작업')
                    require(r.get('status') == 'complete', f'{where}: {r.get("status")}; reconcile/사람 확인 전에는 합치지 않습니다.')
                    require(fingerprint({k: r[k] for k in JOB_KEYS}) == r['request_sha256'], f'{where}: 기록 내용과 fingerprint 불일치')
                    require(verify_existing(job_by_key[key], r), f'{where}: 파일 없음')
                    duration(EVAL / r['path'])
                    if key in current:
                        require(same_identity(current[key], r), f'{where}: 전역 manifest 기존 기록과 충돌')
                        extra = {k: v for k, v in r.items() if k not in current[key]}
                        if extra:
                            enrich.append((current[key], extra))
                        skipped += 1
                        continue
                    if key in incoming:
                        require(same_identity(incoming[key], r), f'{where}: 다른 state-dir 기록과 충돌')
                        skipped += 1
                        continue
                    incoming[key] = r
                for run in state['runs']:
                    if run.get('run_id') not in known_runs:
                        known_runs.add(run.get('run_id'))
                        runs.append({**run, 'merged_from': str(sd), 'merged_at': now()})
        cast_changes = {lang: sorted(k for k in merged_config['casting'][lang] if merged_config['casting'][lang][k] != config['casting'][lang][k]) for lang in by_lang}
        result = {'new_files': len(incoming), 'already_merged_or_duplicate': skipped, 'enriched_existing': len(enrich),
                  'new_runs': len(runs), 'by_language': dict(Counter(k[0] for k in incoming)),
                  'casting_slots_filled': {l: s for l, s in cast_changes.items() if s}}
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if not execute:
            print('DRY RUN: manifest/voice-config 변경 없음. 합치려면 --execute.')
            return result
        order = {key_of(j): i for i, j in enumerate(all_jobs)}
        value['files'].extend(sorted(incoming.values(), key=lambda r: order[key_of(r)]))
        for record, extra in enrich:
            record.update(extra)
        value['runs'].extend(runs)
        if any(cast_changes.values()):
            save(config_path, merged_config)
        save(HERE / 'manifest.json', value)
        print('합치기 완료.')
        return result


def reconcile(lang, state_dir, execute):
    langs = selected_langs(lang)
    require(state_dir is None or len(langs) == 1, '--state-dir 는 언어 하나(--lang X)와 함께 씁니다.')
    hashes = inputs()[3]
    with locked(langs, state_dir) if execute else ExitStack():
        if state_dir is not None:
            target, path = state_manifest(state_dir, langs[0], hashes), state_path(state_dir, langs[0])
        else:
            target, path = manifest(hashes), HERE / 'manifest.json'
        result = reconcile_records(target, apply=execute)
        if execute:
            save(path, target)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result['candidates']:
        print('needs_review 기록은 자동 완료하지 않습니다. 후보 history 를 사람이 확인하세요.')
    return result


def validate(stage, lang='all', state_dir=None):
    langs = selected_langs(lang)
    require(state_dir is None or len(langs) == 1, '--state-dir 는 언어 하나(--lang X)와 함께 씁니다.')
    config = load_config(langs, state_dir)
    _, all_jobs, hashes = build_jobs('full', langs, config)
    _, jobs, _ = build_jobs(stage, langs, config)
    value, state, records = open_records(hashes, langs, state_dir)
    issues, missing, found = [], [], Counter()
    selected = {key_of(j) for j in jobs}
    for job in all_jobs:
        try:
            record = records.get(key_of(job))
            if not verify_existing(job, record):
                if key_of(job) in selected:
                    missing.append(job['path'])
                continue
            seconds = duration(EVAL / job['path'])
            found[job['lang']] += 1
            if seconds < 0.8 or seconds > 60:
                issues.append({'path': job['path'], 'reason': 'duration_outlier', 'duration_sec': seconds})
        except (ValueError, RuntimeError):
            issues.append({'path': job['path'], 'reason': 'file/manifest/settings/hash/decode mismatch'})
    expected_paths = {j['path'] for j in all_jobs}
    roots = [HERE] if set(langs) == set(LANGS) else [HERE / l for l in langs]
    unexpected = sorted(str(p.relative_to(EVAL)) for root in roots if root.exists() for p in root.rglob('*.mp3') if str(p.relative_to(EVAL)) not in expected_paths)
    in_scope = [r for r in list(value['files']) + (state['files'] if state else []) if r['lang'] in langs]
    unique = {key_of(r): r for r in in_scope}.values()
    failures = [{'lang': r['lang'], 'sentence_id': r['sentence_id'], 'status': r.get('status')} for r in unique if r.get('status') != 'complete']
    done = [r for r in unique if r.get('status') == 'complete']
    report = {
        'stage': stage, 'langs': list(langs), 'state_dir': str(state_dir) if state_dir else None,
        'created_at': now(), 'input_sha256': hashes, 'expected_stage_files': len(jobs),
        'expected_full_files': len(all_jobs), 'verified_files': sum(found.values()), 'by_language': dict(found),
        'missing': missing, 'issues': issues, 'unexpected_files': unexpected, 'failures': failures,
        'passed': not (missing or issues or unexpected or failures),
        'tts_characters_completed': sum(len(r['tts_text']) for r in done),
        'credits_reported_by_history': sum(r.get('credits_reported_by_history', 0) for r in done),
        'files_with_history_usage': sum('credits_reported_by_history' in r for r in done),
        'usage_runs': value['runs'] + (state['runs'] if state else []),
        'limitations': ['Duration screening flags <0.8s or >60s; it does not detect all omitted words or long silences.', 'Native accent, brand pronunciation, perceived age, style and pacing require listening.', 'Provider age labels (young/middle_aged) are not exact 10-year age bands.', 'Account usage deltas may include concurrent usage or a billing-period reset.'],
    }
    if state_dir is not None:
        save(Path(state_dir) / f'validation-{langs[0]}.json', report)
    elif set(langs) == set(LANGS):
        save(HERE / 'validation.json', report)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return report['passed']


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('command', choices=('check', 'plan', 'account', 'models', 'voices', 'generate', 'validate', 'budget', 'merge', 'reconcile'))
    parser.add_argument('--stage', choices=('pilot', 'full'), default='pilot')
    parser.add_argument('--lang', choices=('all',) + LANGS, default='all')
    parser.add_argument('--state-dir', action='append', default=[], help='언어별 작업 상태 디렉토리(merge/budget 은 여러 번 가능)')
    parser.add_argument('--credit-cap', type=int, help='이 워커에 배정된 크레딧 상한(budget 결과)')
    parser.add_argument('--offline', action='store_true', help='budget: 계정 조회 생략')
    parser.add_argument('--execute', action='store_true', help='generate: 유료 생성 / merge·reconcile: 파일 쓰기')
    args = parser.parse_args()
    multi = args.command in ('merge', 'budget')
    require(multi or len(args.state_dir) <= 1, '이 명령은 --state-dir 를 하나만 받습니다.')
    state_dir = None if multi or not args.state_dir else Path(args.state_dir[0]).resolve()
    if args.command in ('account', 'models', 'voices'):
        endpoint = {'account': '/v1/user/subscription', 'models': '/v1/models', 'voices': '/v1/voices'}[args.command]
        result = api_json(endpoint)
        if args.command == 'account':
            result = {k: result.get(k) for k in ('tier', 'status', 'character_count', 'character_limit', 'next_character_count_reset_unix', 'voice_limit')}
        elif args.command == 'voices':
            result = [{'voice_id': v['voice_id'], 'name': v['name'], 'labels': v.get('labels', {}), 'description': v.get('description')} for v in result['voices']]
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.command == 'validate':
        return 0 if validate(args.stage, args.lang, state_dir) else 1
    elif args.command == 'generate':
        generate(args.stage, args.execute, args.lang, state_dir, args.credit_cap)
    elif args.command == 'budget':
        budget(args.stage, args.lang, [Path(p).resolve() for p in args.state_dir], args.offline)
    elif args.command == 'merge':
        merge([Path(p).resolve() for p in args.state_dir], args.execute)
    elif args.command == 'reconcile':
        reconcile(args.lang, state_dir, args.execute)
    else:
        langs = selected_langs(args.lang)
        config = load_config(langs, state_dir)
        config, jobs, hashes = build_jobs(args.stage, langs, config)
        print(json.dumps({'inputs_valid': True, 'input_sha256': hashes, 'stage': args.stage, 'langs': list(langs), 'model': config['model'], **summary(jobs), 'estimate': estimate(jobs, config)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, RuntimeError, KeyError, OSError) as exc:
        # Never print HTTP bodies, environment values, or a traceback with locals.
        if isinstance(exc, OSError):
            print('ERROR: local file or I/O operation failed.', file=sys.stderr)
        else:
            print(f'ERROR: {exc}', file=sys.stderr)
        sys.exit(1)
