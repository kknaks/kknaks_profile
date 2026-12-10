---
sot: here
status: active
---

# chorus-sing

MusicXML 악보(음표 + 한글 가사)를 **DiffSinger ONNX 보이스뱅크**로 노래 wav 로 만드는 파이썬 CLI PoC.
OpenUtau 같은 GUI 없이 `onnxruntime` 만으로 돈다. 첫 곡은 「섬집 아기」 합창 편곡의 멜로디 한 줄.

## 코드 위치

| 항목 | 경로 |
|---|---|
| 코드 레포 | `https://github.com/kknaksss/chorus-sing`(private) · 로컬 `/Users/kknaks/git/toy_pr2/chorus-sing` |
| 착수 입력 | `reference/2026-11-17-cores/CLAUDE_CODE_PROMPT.md` · 악보(원본 PDF · 멜로디 MusicXML)는 코드 레포 `scores/seomjip-agi/`(저작권 · 공개 레포엔 gitignore) |
| 보이스뱅크 | 레포 밖 `~/.local/share/chorus-sing/voicebanks/<이름>/` — TOS 때문에 커밋 금지 |
| 시험 결과 | 레포 밖 `~/.local/share/chorus-sing/out/`(phrase1 · full wav) · 일회용 스크립트 `~/.local/share/chorus-sing/poc/scripts/synth.py` |

## 현재 상태

| Area | Status | Next |
|---|---|---|
| Baseline | — (조사 리포트만 · melody-render 아카이브) | 리포트 → BASE-001 |
| Decision | — | 리포트 「정할 것」 13건(약관 · phonemizer · 사전 밖 음절 …) |
| Spec | — | — |
| Work | — | — |

## 최근 로그

- 2026-12-10: melody-render 마감 — LIEE 실측 리포트 · 일회용 스크립트로 섬집아기 곡 전체 합성(168.8 s) · 회고 [log/2026-12-10-melody-render.md](log/2026-12-10-melody-render.md) · 개념 2건. 제품 코드 · 스펙은 다음 작업.

- 2026-11-17: 착수. private 레포 `kknaksss/chorus-sing` 생성. 첫 단계는 LIEE 보이스뱅크 조사(사용자 결정).

<!-- work-links:start -->
## 작업 기록

[[para/projects/summer-star/chorus-sing/work-index|진행 중·완료된 작업 목록]]
<!-- work-links:end -->
