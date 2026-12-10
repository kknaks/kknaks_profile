"""Read-only audio/source checks; writes only this language's audit JSON."""
from pathlib import Path
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import math
import re
import runpy
import subprocess

state_dir = Path(__file__).resolve().parent
root = state_dir.parents[4]
audio = root / 'para/projects/summer-star/interpret-pwa/eval/audio'
g = runpy.run_path(str(audio / 'generate.py'), run_name='ko_final_audit')
config = g['load_config'](('ko',), state_dir)
_, jobs, hashes = g['build_jobs']('full', ('ko',), config)
global_manifest, shard, records = g['open_records'](hashes, ('ko',), state_dir)
baseline = g['read'](state_dir / 'pre-generation-baseline.json')
assert all(hashlib.sha256(Path(path).read_bytes()).hexdigest() == sha for path, sha in baseline['protected_hashes'].items())
for key, value in baseline['pilot_ko_casting'].items():
    assert config['casting']['ko'][key] == value
for sid, value in baseline['pilot_ko_records'].items():
    row = records.get(('ko', sid))
    assert row['request_sha256'] == value['request_sha256']
    assert row['sha256'] == value['sha256']

def check(job):
    row = records.get((job['lang'], job['sentence_id']))
    assert g['verify_existing'](job, row)
    path = g['EVAL'] / job['path']
    probe = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_name,sample_rate,channels', '-of', 'json', str(path)]))
    decode = subprocess.run(['ffmpeg', '-v', 'info', '-i', str(path), '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True)
    assert decode.returncode == 0, job['path']
    peak = re.search(r'max_volume: ([^ ]+) dB', decode.stderr)
    mean = re.search(r'mean_volume: ([^ ]+) dB', decode.stderr)
    assert peak and mean, job['path']
    seconds = float(probe['format']['duration'])
    max_db = float(peak.group(1)); mean_db = float(mean.group(1))
    assert math.isfinite(max_db) and max_db > -45, job['path']
    assert math.isfinite(seconds) and seconds > 0, job['path']
    ignored = subprocess.run(['git', 'check-ignore', '--quiet', str(path)], capture_output=True)
    assert ignored.returncode == 0, job['path']
    direction = row['settings']['direction']
    slot = direction['speaker'] + '|' + direction['voice']
    cast = config['casting']['ko'][slot]
    assert row['voice_id'] == cast['voice_id']
    assert cast['source_labels']['language'] == 'ko'
    assert cast['source_labels']['gender'] == ('female' if '|여 ' in slot else 'male')
    return {'sentence_id': job['sentence_id'], 'path': job['path'], 'duration_sec': seconds,
            'sha256': row['sha256'], 'voice_id': row['voice_id'], 'slot': slot,
            'max_volume_db': max_db, 'mean_volume_db': mean_db,
            'full_decode_ok': True, 'git_ignored': True, 'streams': probe['streams']}

with ThreadPoolExecutor(max_workers=2) as pool:
    checks = list(pool.map(check, jobs))
actual = {str(p.relative_to(g['EVAL'])) for p in (audio / 'ko').glob('*.mp3')}
expected = {j['path'] for j in jobs}
assert actual == expected and len(checks) == 174
slots = defaultdict(set)
for item in checks:
    slots[item['slot']].add(item['voice_id'])
assert all(len(v) == 1 for v in slots.values()) and len(slots) == 16
staff = {v['voice_id'] for k, v in config['casting']['ko'].items() if k.startswith('staff|')}
customer = {v['voice_id'] for k, v in config['casting']['ko'].items() if k.startswith('customer|')}
assert not staff & customer
report = {
    'lang': 'ko', 'files': 174, 'missing': [], 'unexpected': [], 'failed_decode': [],
    'duration_outliers': [r['sentence_id'] for r in checks if not 0.8 <= r['duration_sec'] <= 60],
    'duration_min_sec': min(r['duration_sec'] for r in checks),
    'duration_max_sec': max(r['duration_sec'] for r in checks),
    'duration_total_sec': sum(r['duration_sec'] for r in checks),
    'protected_input_and_pilot_hashes_unchanged': True, 'protected_file_count': len(baseline['protected_hashes']),
    'pilot_request_fingerprints_unchanged': True, 'slot_voice_consistency': {k: sorted(v) for k, v in slots.items()},
    'staff_customer_voice_overlap': [], 'provider_metadata_gender_and_language_match': True,
    'all_audio_git_ignored': True, 'full_decode_and_non_silent_peak_checks_passed': True,
    'direct_listening_performed': False, 'paid_asr_performed': False,
    'limitations': ['Provider metadata validates the assigned voice, not perceived output gender or exact age.', 'Peak-volume screening detects fully silent/very quiet output, not omitted words or mispronunciation.', 'Brand pronunciation, natural accent, style and pace require listening or a separately authorized ASR review.'],
    'checks': checks,
}
g['save'](state_dir / 'audit-ko.json', report)
print(json.dumps({k: v for k, v in report.items() if k not in ('checks', 'slot_voice_consistency')}, ensure_ascii=False, indent=2))
