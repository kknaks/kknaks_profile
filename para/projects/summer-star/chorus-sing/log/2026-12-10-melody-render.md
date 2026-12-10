
# 작업 요약 — melody-render (chorus-sing)

기간: `2026-11-17` ~ `2026-12-10`
결과: 조사 단계에서 마감 — LIEE 보이스뱅크 실측 리포트 + 일회용 스크립트로 섬집아기 곡 전체 wav 합성 성공(168.8 s · CPU 93 s). 제품 코드 · BASE · DEC · SPEC 은 만들지 않았다. 문서 kknaks_profile 착수 커밋 `b9a0947f`, 코드 레포 `kknaksss/chorus-sing`(private) 은 README · 시험 악보만.

## 1. 무엇을 했나

MusicXML 악보(음표 + 한글 가사)를 DiffSinger ONNX 보이스뱅크로 노래 wav 로 만드는 파이썬 CLI 를 하고 싶었다(원안 `reference/2026-11-17-cores/CLAUDE_CODE_PROMPT.md`).
원안이 「보이스뱅크를 먼저 열어 입출력을 확인하고 구현하라」고 해서, 스펙 전에 조사 워커 하나로 LIEE(MM2.8)를 받아 ONNX 9개 입출력 · 한국어 사전 · OpenUtau(08222cb7) 의 텐서 생성 자리를 파일:줄로 실측했다.
중간에 사용자가 「약관은 나중, 되는지부터」로 범위를 넓혀, 같은 워커가 OpenUtau 처리 순서를 일회용 `synth.py` 로 옮겨 첫 프레이즈(17.3 s)와 곡 전체(168.8 s)를 실제로 합성했다.
결과 wav 는 `~/.local/share/chorus-sing/out/`, 스크립트는 `~/.local/share/chorus-sing/poc/scripts/` 에 남겼다. 다음 판은 이 리포트를 BASE-001 로 올리고 「정할 것」 13건으로 DEC 를 닫는 데서 시작한다.

## 2. 적용한 기술·개념

- **노래 합성을 모델 여러 개의 사슬로 본다(DiffSinger · OpenUtau 형식)** — [[para/areas/concept/ai/singing-voice-synthesis-pipeline|singing-voice-synthesis-pipeline]]
  - 왜 이걸 골랐나: 원안은 「일반적인 구조」를 적어 줬지만, 실물을 열자 LIEE 에는 화자 embed · 언어 ID · `ko/` 접두사가 없고 acoustic 이 `tension · gender · velocity · steps` 를 필수로 받았다. 원안대로 짰으면 입력부터 틀렸다 — 그래서 문서보다 `get_inputs()` 실측을 기준으로 삼았다
  - 무엇이 어려웠나: 같은 음소열을 모델마다 다른 표로 토큰화해야 했다(pitch 는 11묶음 ID, 나머지는 72개 ID). 보코더도 dsconfig 이름(`pc_nsf_hifigan…`)이 아니라 `dsvocoder/vocoder.yaml` 이 가리키는 `nsf_hifigan.onnx` 를 OpenUtau 가 실제로 쓴다. 단위도 섞인다 — pitch 출력 · variance 입력은 반음, acoustic · vocoder 의 f0 는 Hz. 프레임은 `hop/sr`(11.61 ms), ms → 프레임은 누적 합 반올림이라 음소마다 따로 반올림하면 길이가 어긋난다
  - 근거: `research-voicebank.md` Q4 · Q7 · Q9-1~5 · 15~16

- **한국어 음운 변동 → 음절 사전 조회의 빈틈** — [[para/areas/concept/ai/korean-sound-change-dictionary-gap|korean-sound-change-dictionary-gap]]
  - 왜 이걸 골랐나: 원안은 OpenUtau `DiffSingerKoreanPhonemizer`(EX3, 변동 규칙 적용 뒤 사전 조회)를 참고하라 했고 워커도 그걸 옮겼다. LIEE README 가 권하는 건 다른 쪽(Cardroid6 G2P, 변동 없이 음절 사전 조회)이라 둘 중 무엇이 맞는지는 열어 둔 채 원안 쪽으로 먼저 돌려 봤다
  - 무엇이 어려웠나: 변동 결과(있→읻 · 못→몯 · 랫→랟)가 KS X 1001 2,350 음절 사전에 없어 곡 전체에서 4음절이 무음(SP)이 됐다. 원래 음절은 사전에 있고, 사전이 받침 소리를 이미 적어 둔 항목도 있어 변동이 이중 적용되는 구조다. 「연음은 되는데 받침 중화가 사전 밖으로 떨어진다」는 걸 실행 WARN 으로 알았다
  - 근거: `research-voicebank.md` Q5 · Q6 · Q9-6 · Q10 WARN 4건

## 3. 막혔던 것 / 사고

- orca 가 Run 필수로 바뀌어 `task-create` 가 `run_required` 를 냈고, 파싱한 id 가 요청 id 라 `dispatch` 가 `task_not_found` 로 튕겼다 → `task-list` 오류 본문으로 알았다 → `orchestration run-create` 뒤 다시 만들어 발주. 런북 STEP 5 에는 아직 Run 이 없다
- 약관 조항 3개(다른 합성 프로그램으로 포팅 시 연락 · 생성형 AI 맥락 금지 · 원본 데이터 온라인 호스팅 금지)가 원안 용도에 걸릴 수 있어 워커가 질문을 올렸다 → 코디는 「로컬 실측까지만 · 원문 인용」으로 묶었는데, 사용자는 「되는지부터 테스트」를 원했다 → 범위를 넓혀 곡 전체 합성까지 갔다. 처음 브리프에서 「곡 전체 합성 금지」로 묶은 것이 사용자 의도보다 좁았다
- 워커 scratchpad 가 `/private/tmp` 라 시험 스크립트가 휘발될 수 있었다 → 마감 전에 `~/.local/share/chorus-sing/poc/` 로 옮겼다
- 섬집아기 PDF · MusicXML 이 공개 문서 레포에 커밋될 뻔했다(기존 reference 관례는 전부 커밋) → 사용자 결정으로 프롬프트만 커밋, 악보는 private 레포 `scores/seomjip-agi/` 로

## 4. 결정

| 날짜 | 결정 | 왜 |
|---|---|---|
| 2026-11-17 | 코드는 새 private 레포 `kknaksss/chorus-sing`, 문서는 `para/projects/summer-star/chorus-sing/` · 이름 `chorus-sing` | 사용자 선택 |
| 2026-11-17 | 첫 단계 = LIEE 조사(TIGER · Nishiren 은 받지 않음) | 사용자 선택 |
| 2026-11-17 | 보이스뱅크 · 결과물은 레포 밖 `~/.local/share/chorus-sing/` | 약관 · 커밋 방지(코디 기본값) |
| 2026-11-17 | ~~곡 전체 합성 금지, 1~2초 wav 만~~ → 11-17 뒤집음: 약관은 나중, 실제 합성으로 되는지 먼저 | 사용자 지시 |
| 2026-12-10 | 공개 레포엔 `CLAUDE_CODE_PROMPT.md` 만 커밋, 악보 두 파일은 private 레포 + gitignore | 사용자 선택(저작권 있는 곡 · 편곡) |
| 2026-12-10 | 조사 단계에서 마감 | 사용자 지시 |

## 5. 날짜별 로그

- `2026-11-17` 착수 — private 레포 생성 · config · 역할 · README · LIEE 조사 발주 · 약관 질문 처리 · 범위를 실제 합성으로 넓힘 · 곡 전체 wav 합성 완료
- `2026-12-10` 마감 — 악보를 private 레포로 · 착수 파일 커밋 · 회고 · 개념 2건 · 아카이브

## 6. 산출물

프로젝트와 당시 작업 문서는 `sync-work-links.py`가 만드는 작업 목차로 연결한다.
아래에는 판단의 근거가 된 리포트·PR·커밋을 구체적으로 남긴다.

- spec PR: 없음(문서 단계 전)
- code PR: 없음 — `kknaksss/chorus-sing` main 직접 `685af35`(레포 시작) · `9cbcda9`(시험 악보)
- 커밋: kknaks_profile `b9a0947f` — 착수(설정 · 역할 · README · 원안 프롬프트)
- 리포트: `research-voicebank.md`(Q1~Q10 · 정할 것 13) · 추가 지시 `research-instructions-2.md`
- 로컬(레포 밖): wav `~/.local/share/chorus-sing/out/{phrase1,full}.wav` · 스크립트 · 로그 `~/.local/share/chorus-sing/poc/` · 보이스뱅크 `~/.local/share/chorus-sing/voicebanks/LIEE/`

## 7. 잔여

- 사용자 청취 판정이 기록되지 않았다 — 가사가 들리는지 · 37마디 조바꿈 음정 · 무음 4곳
- 리포트 「정할 것」 13건 — 특히 ① LIEE 약관 3조항(+1)과 보코더 CC BY-NC-SA 4.0 ② 한국어 phonemizer EX3 vs Cardroid6 ③ 사전에 없는 변동 음절 처리
- BASE-001 · DEC-001 · SPEC · WORK · 제품 코드(`sing` 패키지) 전부 다음 작업에서. config 에 코드 워커가 아직 없고, 코드 워크트리 전에 `orca repo add` 가 필요할 수 있다
- 런북 STEP 5 에 `orchestration run-create` 단계가 없다(이번에 손으로 했다)
- 섬집아기 멜로디 MusicXML 의 원본 PDF 대조(틀린 음 찾기)는 안 했다

<!-- work-links:start -->
## 작업 기록

- [[orchestration/work/_archive/chorus-sing/melody-render/README|melody-render]]
<!-- work-links:end -->
