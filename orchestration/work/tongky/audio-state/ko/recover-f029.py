"""Recover an already charged F-029 history item. GET only; never generates audio.

API references:
https://elevenlabs.io/docs/api-reference/history/get
https://elevenlabs.io/docs/api-reference/history/get-audio
"""
from pathlib import Path
import datetime
import hashlib
import json
import runpy
import subprocess
from urllib.parse import urlencode

state = Path(__file__).resolve().parent
root = state.parents[4]
audio = root / 'para/projects/summer-star/interpret-pwa/eval/audio'
runner = runpy.run_path(str(audio / 'generate.py'), run_name='recover_existing_ko_history')
manifest_path = state / 'manifest-ko.json'
manifest = json.loads(manifest_path.read_text())
rows = [r for r in manifest['files'] if r['sentence_id'] == 'F-029' and r['lang'] == 'ko']
assert len(rows) == 1
record = rows[0]
if record['status'] == 'complete':
    print('Already recovered; no write and no paid request.')
    raise SystemExit(0)
assert record['status'] == 'requesting'
started = datetime.datetime.fromisoformat(record['created_at']).timestamp()
history = runner['api_json']('/v1/history?' + urlencode({'page_size': 100, 'voice_id': record['voice_id']}))
matches = []
for item in history['history']:
    if not started - 2 <= item['date_unix'] <= started + 120:
        continue
    detail = runner['api_json']('/v1/history/' + item['history_item_id'])
    dialogue = detail.get('dialogue') or []
    if (detail['model_id'] == record['model']
        and len(dialogue) == 1
        and dialogue[0]['voice_id'] == record['voice_id']
        and dialogue[0]['text'] == record['tts_text']
        and detail.get('output_format') == record['settings']['output_format']
        and detail.get('settings', {}).get('stability') == record['settings']['voice_settings']['stability']):
        matches.append(detail)
assert len(matches) == 1, f'Unique history match required, found {len(matches)}'
detail = matches[0]
payload, _ = runner['request']('/v1/history/' + detail['history_item_id'] + '/audio')
digest = hashlib.sha256(payload).hexdigest()
path = root / 'para/projects/summer-star/interpret-pwa/eval' / record['path']
part = path.with_name(path.name + '.part')
part.write_bytes(payload)
seconds = runner['duration'](part)
decode = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(part), '-f', 'null', '-'], capture_output=True)
assert decode.returncode == 0
assert seconds > 0
if path.exists():
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    part.unlink()
else:
    part.replace(path)
evidence = {
    'sentence_id': 'F-029', 'status': 'recovered_from_existing_history',
    'history_item_id': detail['history_item_id'], 'request_id': detail['request_id'],
    'request_created_at': record['created_at'], 'history_date_unix': detail['date_unix'],
    'model_voice_text_output_format_stability_match': True, 'unique_matches': 1,
    'history_dialogue': detail['dialogue'], 'sha256': digest, 'duration_sec': seconds,
    'credits_already_charged': detail['character_count_change_to'] - detail['character_count_change_from'],
    'new_paid_post_count': 0,
    'limitation': 'Provider history omits seed/similarity; exact voice/text/model/time and durable local request fingerprint identify this existing request.',
    'reason': 'Coordinator briefly stopped generation after a billing question, then user immediately clarified to continue. No failed POST was replayed.',
    'documentation': ['https://elevenlabs.io/docs/api-reference/history/get', 'https://elevenlabs.io/docs/api-reference/history/get-audio'],
}
record.update(status='complete', request_id=detail['request_id'], history_item_id=detail['history_item_id'],
              sha256=digest, duration_sec=seconds, credits_reported_by_history=evidence['credits_already_charged'],
              recovered_from_history=True, recovery_evidence='recover-f029-evidence.json')
runner['save'](state / 'recover-f029-evidence.json', evidence)
runner['save'](manifest_path, manifest)
print(json.dumps({k: evidence[k] for k in ['sentence_id', 'unique_matches', 'duration_sec', 'credits_already_charged', 'new_paid_post_count']}, ensure_ascii=False))
