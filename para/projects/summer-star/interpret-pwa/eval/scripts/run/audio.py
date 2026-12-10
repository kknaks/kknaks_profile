"""audio — mp3 → 엔진 형식. Soniox · DeepL 은 mp3 그대로, GPT 만 24 kHz PCM16 mono(문서: WS 는 이 형식만).

조각 = 0.1초(config chunk_sec). 끝 무음 = 2초(config tail_silence_sec) — 같은 형식으로 이어 붙인다.
- mp3: 바이트를 소리 길이에 비례해 0.1초 몫으로 자른다(CBR 128 kbps 라 조각마다 거의 같은 길이). 무음도 같은
  설정(44.1 kHz · mono · 128 kbps) mp3 로 만들어 이어 보낸다 — 「mp3 프레임을 바이트로 잘라 이어 보내도 디코더가
  받는다」는 가정(문서에 조각 경계 조건 없음 · DeepL 은 「조각당 최대 1초/100KB」만).
- pcm24k: ffmpeg 로 변환해 캐시(eval/.cache/ · git 제외). 0.1초 = 4,800바이트. 무음 = 0 바이트열.
변환 결과는 원본 sha256 이 같으면 다시 쓰지 않는다.
"""

import math
import subprocess
from dataclasses import dataclass

from common.data import sha256_file
from common.paths import CACHE

PCM_RATE = 24000
PCM_BYTES_PER_SEC = PCM_RATE * 2  # 16-bit mono


@dataclass
class Prepared:
    kind: str  # "mp3" | "pcm24k"
    speech: list[bytes]  # 말 조각(0.1초씩)
    silence: list[bytes]  # 끝 무음 조각
    speech_sec: float
    silence_sec: float

    @property
    def sent_sec(self) -> float:
        return self.speech_sec + self.silence_sec


def _ffmpeg(args: list[str]) -> None:
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def _split_even(data: bytes, n: int) -> list[bytes]:
    n = max(1, n)
    size = len(data) / n
    return [data[round(i * size):round((i + 1) * size)] for i in range(n)]


def _mp3_silence(sec: float) -> bytes:
    path = CACHE / "silence" / f"mp3_44100_mono_128k_{sec:.1f}s.mp3"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        _ffmpeg(["-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", f"{sec}", "-c:a", "libmp3lame",
                 "-b:a", "128k", "-write_xing", "0", "-id3v2_version", "0", str(path)])
    return path.read_bytes()


def to_pcm24k(src_path, src_sha256: str) -> bytes:
    rel = src_path.parent.name + "/" + src_path.stem
    out = CACHE / "pcm24k" / f"{rel}.{src_sha256[:12]}.pcm"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        tmp = out.with_suffix(".part")
        _ffmpeg(["-i", str(src_path), "-ac", "1", "-ar", str(PCM_RATE), "-f", "s16le", "-acodec", "pcm_s16le", str(tmp)])
        tmp.replace(out)
    return out.read_bytes()


def prepare(kind: str, src_path, src_sha256: str, speech_sec: float, chunk_sec: float, silence_sec: float,
            verify_sha: bool = True) -> Prepared:
    if verify_sha and sha256_file(src_path) != src_sha256:
        raise ValueError(f"음성 해시가 manifest 와 다름: {src_path}")
    n_silence = round(silence_sec / chunk_sec)
    if kind == "mp3":
        data = src_path.read_bytes()
        speech = _split_even(data, math.ceil(speech_sec / chunk_sec))
        silence = _split_even(_mp3_silence(silence_sec), n_silence) if n_silence else []
        return Prepared(kind, speech, silence, speech_sec, silence_sec)
    if kind == "pcm24k":
        pcm = to_pcm24k(src_path, src_sha256)
        step = int(PCM_BYTES_PER_SEC * chunk_sec)
        speech = [pcm[i:i + step] for i in range(0, len(pcm), step)]
        silence = [b"\x00" * step for _ in range(n_silence)]
        return Prepared(kind, speech, silence, len(pcm) / PCM_BYTES_PER_SEC, n_silence * chunk_sec)
    raise ValueError(f"알 수 없는 오디오 형식: {kind}")
