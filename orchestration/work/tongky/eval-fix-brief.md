# 발주서 — 평가 스크립트 시범 뒤 고침 (eval-fix)

작업 위치 `para/projects/summer-star/interpret-pwa/eval/scripts/` · 앞선 구현 보고 `orchestration/work/tongky/eval-runner-report.md` · 설계 `orchestration/work/tongky/eval-plan.html` §p3.
시범 결과 `eval/results/pilot-1/` (sheet · raw · scores · summary) 를 근거로 아래 3건을 고친다. **유료 API 호출 0회**(실물 재시험은 코디가 한다).

## 1. GPT 번역 텍스트 빠짐 (run/engines/gpt.py · stream)
- 증상: pilot-1 GPT 4칸(ko-ja F-037 · ko-ja P-068 · ko-th P-068 · th-ko F-037)에서 `session.output_transcript.delta` 0개인데 `session.output_audio.delta` 는 47~61개(번역 음성 9~12초)가 왔다. ko-ja F-012 · live-3 ko-th F-012 는 자막이 문장 뒷부분만 왔다. raw: `results/pilot-1/raw/<쌍>/gpt.jsonl`.
- 추정: 끝 신호(session.close)를 너무 일찍 보내 자막이 다 오기 전에 닫힌다.
- 고침(사용자 결정 = 가): **자막이 다 올 때까지 기다린 뒤 닫는다.** 끝 무음 2초 뒤에도 세션에 무음을 계속 붙이면서(가이드 「Keep appending silence while the session is active」) 출력(오디오 · 자막 델타)이 일정 시간(설정값, 예 1.5초) 멈출 때까지 기다리고, 그다음 session.close. 최대 대기 상한도 설정값. 기다린 무음 길이는 기록(비용 · 지연 계산에 반영할 수 있게 `extra_silence_ms`).
- 완료 시각(last_final)은 지금처럼 마지막 자막 델타 받은 때.
- 시험: 로컬 가짜 서버로 「오디오 델타가 먼저 오고 자막이 늦게 오는」 흐름을 만들어 자막을 다 받는지 확인.

## 2. 시술명 기계 채점 (score/names.py)
- 겹치는 이름 중복 셈: 한 문장에서 「엘라비에」 · 「리투오」 · 「엘라비에 리투오」 · 「엘라비에 리투오 파인」을 각각 세서 분모가 부풂(pilot-1 P-068). → 원문에 **실제로 나온 자리** 단위로 센다(가장 긴 이름이 겹치는 짧은 이름을 덮는다). 근거: `data/ko-sentences.json` 의 문장 `forms` · `names`.
- X→ko 에서 결과에 그 이름의 **영문 고정 표기**(check/decisions.json fixed_names notation, 예 Elravie Re2O)나 허용 현지명이 있으면 맞음으로 인정(지금은 한국어 forms 만 인정 → 빠짐).
- 이름 표 `check/names-by-lang.json` 이 생기면(다른 워커가 만드는 중) ko→X 에서 쓰는 지금 경로 그대로 둔다. 이 표의 `accepted` 는 X→ko 에서도 맞음으로 인정한다.

## 3. 수치 정규화 (score/normalize.py · numbers.py)
- 「50개의 단위」 · 「50 개 단위」 같은 꼴을 (50, unit) 으로 못 읽어 틀림(pilot-1 en-ko F-012 deepl). pilot-1 scores.json 의 수치 「틀림/빠짐」 전부를 훑어 정규화 빈틈인지 실제 틀림인지 가르고, 빈틈은 고친다. 고친 꼴마다 단위 시험 추가.

## 완료 조건
- pytest 전부 통과(기존 28 + 새 시험).
- `python -m score --run-id pilot-1` 다시 → 고친 뒤 시술명 · 수치 변화를 보고서에 표로(전 → 후, 엔진 × 방향).
- 입력 · 기존 결과(sheet · raw) 수정 없음(scores · summary 는 다시 만들어도 됨).

## 금지
유료 API 호출 · 키 출력 · commit/push · `eval/data` · `audio` · `check` · `engine` 수정.

## 보고
`orchestration/work/tongky/eval-fix-report.md` — 고친 것 · 시험 · 전/후 표 · 코디가 돌릴 GPT 재시험 명령.
