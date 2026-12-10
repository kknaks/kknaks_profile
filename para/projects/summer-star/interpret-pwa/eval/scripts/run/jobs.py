"""jobs — 12쌍 × 174문장 작업 목록 · 음성 · 정답 연결.

ko→X: 원문 = 한국어 확정 문장 · 정답 = 그 언어 확정 번역 · 음성 = audio/ko/<문장>.mp3
X→ko: 원문 = 그 언어 확정 번역 · 정답 = 한국어 원문 · 음성 = audio/<X>/<문장>.mp3
"""

from dataclasses import dataclass, field

from common import data
from common.paths import EVAL


@dataclass
class Job:
    pair: str
    src: str
    tgt: str
    sentence_id: str
    source_text: str
    answer: str
    audio_path: str  # eval/ 기준 상대 경로
    audio_sha256: str
    speech_sec: float
    names: list = field(default_factory=list)  # 한국어 시술명(원문 names)
    forms: list = field(default_factory=list)  # 한국어 문장 속 표기(원문 forms)

    @property
    def direction(self) -> str:
        return "ko→X" if self.src == "ko" else "X→ko"

    @property
    def audio_file(self):
        return EVAL / self.audio_path


def _audio_index() -> dict:
    index = {}
    for item in data.manifest()["files"]:
        if item.get("status") != "complete":
            continue
        index[(item["lang"], item["sentence_id"])] = item
    return index


def build(pairs: list[str] | None = None, sentence_ids: list[str] | None = None) -> dict[str, list[Job]]:
    """{쌍 ID: [Job…]} — 순서는 data/ko-sentences.json 순서. 음성이 없는 문장은 오류로 멈춘다(조용히 빼지 않음)."""
    pairs = pairs or list(data.PAIR_IDS)
    rows = data.sentences()["sentences"]
    if sentence_ids:
        known = {r["id"] for r in rows}
        unknown = [s for s in sentence_ids if s not in known]
        if unknown:
            raise ValueError(f"알 수 없는 문장 ID: {unknown}")
        wanted = set(sentence_ids)
        rows = [r for r in rows if r["id"] in wanted]
    trans = data.translations()
    audio = _audio_index()
    out = {}
    for pid in pairs:
        src, tgt = data.parse_pair(pid)
        jobs = []
        for row in rows:
            sid = row["id"]
            foreign = tgt if src == "ko" else src
            foreign_text = trans[sid][foreign]
            item = audio.get((src, sid))
            if item is None:
                raise ValueError(f"음성 없음: {src}/{sid}")
            jobs.append(Job(
                pair=pid, src=src, tgt=tgt, sentence_id=sid,
                source_text=row["text"] if src == "ko" else foreign_text,
                answer=foreign_text if src == "ko" else row["text"],
                audio_path=item["path"], audio_sha256=item["sha256"], speech_sec=float(item["duration_sec"]),
                names=list(row.get("names", [])), forms=list(row.get("forms", [])),
            ))
        out[pid] = jobs
    return out
