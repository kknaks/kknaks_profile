
# [researcher] LIEE 보이스뱅크 실측 · OpenUtau DiffSinger 입력 텐서 조사

너는 **chorus-sing `researcher` 워커**다. **너는 앞 맥락이 하나도 없다** — 이 브리프와 아래 파일만 믿어라. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/코러스-악보/orchestration/roles/chorus-sing/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/코러스-악보`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 이 워크트리는 **코디네이터 워크트리**다. 코디가 문서를 쓰는 중이다 — 리포트 파일 1개 말고는 아무것도 만들거나 고치지 마라.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/코러스-악보/reference/2026-11-17-cores/CLAUDE_CODE_PROMPT.md` ← 만들려는 것의 원안. 처리 순서 1~8 과 보이스뱅크 후보 표가 있다. **여기 쓰인 모델 구조는 「일반적인 구조」일 뿐이다 — 실물과 다르면 실물이 맞다.**
- `/Users/kknaks/orca/workspaces/kknaks_profile/코러스-악보/reference/2026-11-17-cores/섬집아기_melody.musicxml` ← 첫 입력 악보(멜로디 한 줄 · 76마디 · 가사 107음절).

**기대는 개념** — 해당 없음(조사 단계).

## 2. 배경 / 무엇을 바꾸나

새 PoC `chorus-sing` 을 시작한다: MusicXML(음표 + 한글 가사) → DiffSinger ONNX 보이스뱅크 → 노래 wav 를 `onnxruntime` 만으로 만드는 파이썬 CLI. 아직 코드도 스펙도 없다.

원안은 「**보이스뱅크를 먼저 열어 구조와 각 ONNX 입출력을 확인하고 나서 구현하라**」고 한다. 이 조사가 그 단계다. 리포트는 코디가 BASE-001(baseline)로 끌어올리고, 그걸로 사용자와 결정(DEC) → 스펙(SPEC)을 닫는다. 그래서 **추측이 섞이면 스펙 전체가 틀어진다** — 실측과 소스 줄 번호로만 말해라.

보이스뱅크는 사용자가 **LIEE : Immortal Idol** 1순위로 정했다(https://github.com/julieraptor/DIFFSINGER-LIEE-Immortal-Idol/releases).

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

해당 없음. 산출물은 리포트 1개:

**`/Users/kknaks/orca/workspaces/kknaks_profile/코러스-악보/orchestration/work/melody-render/research-voicebank.md`**

리포트 머리에 조사 날짜 · 받은 릴리스 태그/파일명/크기 · 사용한 onnxruntime·music21·python 버전을 적는다. 본문은 아래 §6 질문 번호(Q1~Q9) 순서 그대로, 끝에 「정할 것」 목록.

## 4. 먼저 읽을 핵심 파일

- 위 §1 두 파일.
- OpenUtau 소스(GitHub `stakira/OpenUtau`, 기본 브랜치) `OpenUtau.Core/DiffSinger/` 전체 — 특히 `DiffSingerRenderer.cs` · `DiffSingerVariance.cs` · `DiffSingerPitch.cs` · `DiffSingerBasePhonemizer.cs` · 한국어 phonemizer(`DiffSingerKoreanPhonemizer.cs`, 그리고 그것이 쓰는 한국어 유틸 — 파일명은 직접 찾아라) · 보코더 · 화자 embed · 언어 ID 처리 자리. 읽은 커밋 sha 를 리포트에 적는다.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(리포 파일 수정 금지 — 브리프가 지정한 리포트 파일 1개만 생성)`
- `~/.local/share/chorus-sing/voicebanks/ (보이스뱅크 다운로드·압축 해제)`
- `자기 scratchpad (모델 입출력 확인용 일회성 스크립트 · venv)`

## 6. 구현 단계 (= 답할 질문)

**Q1. 약관(TOS).** LIEE 릴리스·README 의 이용 약관 원문 요지 — 개인 비상업 PoC 사용 가능 여부, 생성 음성의 사용 범위, 재배포 금지 여부, 크레딧 표기 요구. 원문 위치(URL 또는 파일 경로)를 붙인다. 약관이 사용을 막으면 **여기서 멈추고 §9 질문 채널로 묻는다.**

**Q2. 받기 · 폴더 구조.** 최신 릴리스를 `~/.local/share/chorus-sing/voicebanks/LIEE/` 에 받아 풀고, 트리(깊이 3~4)와 파일 크기를 붙인다. 릴리스가 여러 개(버전 · 언어별)면 목록과 고른 이유.

**Q3. 설정 값.** `character.yaml` · 모든 `dsconfig.yaml`(루트 · dsdur · dspitch · dsvariance · 보코더) 원문 또는 핵심 키 전부 — phonemes 경로, languages, speakers/embeds, hop_size, sample_rate, win/fft, mel 관련, vocoder 이름·경로, use_*_embed, predict_*(energy/breathiness/tension/voicing 등), K_step/max_depth/speedup/steps, augmentation(key shift · speed) 관련 키. 값마다 「무엇에 쓰이는지」를 OpenUtau 소스 파일:줄로.

**Q4. 모델 입출력 실측.** 보이스뱅크 안의 **모든 `.onnx`**(linguistic · dur · pitch · variance · acoustic · vocoder 등)에 대해 `onnxruntime.InferenceSession(...).get_inputs()/get_outputs()` 의 이름 · dtype · shape 를 표로. opset/IR 버전도. 그리고 **각 모델을 더미 입력으로 CPU 에서 한 번씩 돌려** 돌아가는지, 출력 shape, 걸린 시간을 적는다(가능하면 linguistic→dur, linguistic→pitch, acoustic→vocoder 로 이어서 1~2초짜리 실제 wav 한 개를 scratchpad 에 만들어 보면 더 좋다 — 소리 품질 평가는 하지 말고 「파이프라인이 끝까지 돈다」만).

**Q5. 한국어 음소 체계.** 한국어용 `dsdict*.yaml`(또는 그에 해당하는 사전) 위치, 음소 전체 목록(자음/모음 분류 포함), 언어 접두사(예: `ko/`) 규칙, 언어 ID 매핑. LIEE 가 한국어를 **원어민 녹음이 아닌** 방식으로 지원한다면 그 방식.

**Q6. 한국어 phonemizer 로직.** OpenUtau 한국어 DiffSinger phonemizer 가 음절을 어떤 순서로 음소로 바꾸는지 — 초/중/종성 분해, 연음 · 받침 처리, 다음 음절을 보는 규칙, 멜리스마(`+`) 처리, 자음을 앞 음표에 걸치는 방식(음표 경계와 음소 경계). 파일:줄. 그리고 **「엄마가 섬그늘에 굴따러 가면」 이 그 로직 + Q5 사전으로 어떤 음소열이 되는지 손으로 풀어** 적는다(실행할 수 없으면 「손으로 푼 것」이라 표시).

**Q7. 입력 텐서 만드는 법.** OpenUtau 가 각 모델에 넣는 텐서를 어떻게 만드는지 파일:줄로 — 음소 ID · 언어 ID · word_div/word_dur(또는 그에 해당), ph_dur 프레임 변환(반올림 방식 포함), note_midi/note_rest, f0 · retake · expr, 화자 embed(혼합), steps/speedup 인자, 보코더 입력(mel + f0). 프레임 길이 = hop_size / sample_rate 를 어디서 쓰는지.

**Q8. 파이썬 쪽 사정.** (a) 로컬 기본 `python3` 은 3.14 다 — `onnxruntime` · `music21` 휠이 3.14 에 있는지, 없으면 어느 버전으로 고정해야 하는지 실측. (b) `섬집아기_melody.musicxml` 을 music21 로 읽어 — 마디 수, 박자/조표 변화 위치, 템포, 가사 붙은 음 수(원안은 107), 붙임줄·슬러 개수, 쉼표 포함 전체 길이(초) — 를 적는다. 읽기 오류·경고가 있으면 그대로. (c) DiffSinger ONNX 를 파이썬으로 추론하는 **공개 참고 구현**이 있는지(공식 openvpi/DiffSinger 의 deployment·infer 스크립트, 또는 커뮤니티 것 — 비공식 표시). 있으면 URL · 마지막 갱신일 · 우리 용도에 쓸 만한지 한 줄.

**Q9. 함정 목록.** 위를 하다 걸린 것 — 모델 간 버전 불일치, 원안 「일반적인 구조」와 다른 점, 문서에 없는데 실물에 있는 것 등.

## 7. 범위 제약 — 하지 말 것

- 제품 코드(`sing` 패키지)를 짜지 마라. Q4 의 스크립트는 scratchpad 의 일회용이다.
- 결정하지 마라(어느 보이스뱅크 · 어느 python 버전 · pitch 모델 쓸지 등). 「정할 것」으로 모은다.
- TIGER · Nishiren 은 받지 마라(사용자 결정: LIEE 만). 비교가 필요해 보이면 「정할 것」에 한 줄.
- 보이스뱅크 파일을 리포에 복사하지 마라. `kknaksss/chorus-sing` 레포(`/Users/kknaks/git/toy_pr2/chorus-sing`)도 건드리지 마라.
- 원본 PDF 대조(틀린 음 찾기)는 이번 범위가 아니다.

## 8. 검증

```
질문마다 답 + 근거(파일 경로 · 실측 출력 · 공식 URL/소스 파일:줄). 열어 보지 못한 것은 「확인 못 함」. 결정하지 않고 「정할 것」으로 모은다
```

- Q4 는 **실제로 돌린 출력**을 붙인다. 못 돌렸으면 이유.
- 끝내기 전 `git -C /Users/kknaks/orca/workspaces/kknaks_profile/코러스-악보 status --short` 에 리포트 파일 1개만 새로 생겼는지 확인한다.
- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_92e292a7-682e-4fd8-87e7-b100f9bf6715 --from term_e55cca6d-5ffb-4ecb-a97f-49c02bc3b6e1 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_92e292a7-682e-4fd8-87e7-b100f9bf6715 \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_92e292a7-682e-4fd8-87e7-b100f9bf6715 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
