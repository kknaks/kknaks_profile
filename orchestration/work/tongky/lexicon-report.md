# 보고 — 2차 튜닝 공통 단어집 `eval/tuning/lexicon.json`

발주서: `orchestration/work/tongky/lexicon-brief.md` · 2026-12-10 · 커밋 안 함

## 결과

`para/projects/summer-star/interpret-pwa/eval/tuning/lexicon.json` — **631줄** (version `lexicon-1`)

| 종류 | 줄 | 비고 |
|---|---|---|
| 시술명 | 332 | names-by-lang 240 + 시드에만 있는 92 |
| 고민 | 253 | 고민 260 중 7개가 앞 줄과 ko 가 같아 합쳐짐 · `level` 칸 = 대 17 · 중 36 · 소 207 (합친 줄 포함 260 모두 들어 있음) |
| 부위 | 46 | 부위 49 중 3개(입꼬리 · 사각턱 · 종아리)가 시드 줄과 합쳐짐 |

### 원천별 개수

| 원천 | 들어간 줄 | 경로 |
|---|---|---|
| names_by_lang | 240 이름 (1379 이름×언어) | `eval/check/names-by-lang.json` — `accepted[0]` = 대표 · 나머지 = aliases |
| seed | 170 term (proper 74) | interpret-pwa `56e43a0:back/seed/glossary.json` (2026-11-16.11) — vi 칸 · `wrong` · `raw` · `note` 안 옮김 |
| areas | 49 | 상담 부위 표준 49 — **부위 이름 칸만** 읽음 |
| concerns | 260 | `kknaks_profile/orchestration/work/_archive/procedure-hub/phub-ledger-redesign/silver-model/silver/concern.csv` (실버 고민 확정본) — `name_ko` · `name_en` · `level` 만, description 안 옮김 |

- 고민 원천은 `reference/` 아래에 이름 목록 파일이 없었습니다(스킬 문서만 있음). 실버 concern.csv 260행 전부로 갈지 ask 했고 코디가 승인했습니다. `level` 칸도 코디 요청으로 넣었습니다.
- 원천이 겹친 줄: names_by_lang+seed 78 · concerns+seed 5 · areas+seed 2 · areas+concerns+seed 1(사각턱) · areas+concerns 1(이중턱).
- 합친 규칙: ko 가 같으면(공백 무시) 한 줄로 · `type` 은 먼저 들어온 원천(시술명 → 부위 → 고민 순) · 대표 표기는 names-by-lang 이 먼저이고 시드 표기가 다르면 aliases · worker 칸보다 source 칸을 우선. 합쳐진 10건: 입꼬리 · 사각턱 · 종아리(시술명+부위), 주름 · 목주름 · 색소 · 사각턱 · 잇몸미소 · 다한증(시술명+고민), 이중턱(부위+고민).

### worker 가 새로 채운 칸 — 1606칸

| 종류 | worker | source |
|---|---|---|
| 시술명 | 61 (names-by-lang 에 없고 시드에도 없는 언어 칸) | 1931 |
| 부위 | 275 | 1 (이중턱 en 은 고민 원천 표기) |
| 고민 | 1270 (en 5칸 포함 — concern.csv 에 name_en 이 빈 5행: 밀도모반 · 이상혈관종 · 홍반혈관종 · 루주스 얼굴혈관종 · 여성 남성형 탈모) | 248 (en) |

언어별 worker: th 326 · ja 304 · zh 301 · yue 301 · zh-Hant 299 · en 75.
번역은 원천 목록만 보고 지었습니다. 시험 문장(`eval/data/*`)과 1차 결과(`eval/results/*`)는 열지 않았고, names-by-lang 의 `sentences` · `missing` 칸도 낱말 고르는 데 쓰지 않았습니다.

## 검사 (직접 돌린 결과)

| 검사 | 결과 |
|---|---|
| 7개 언어 빈 칸 | **0** |
| ko 중복 | **0** (참고: 시드 ph-097 「시그니처프로그램」의 ko_aliases 「시그니처 프로그램」이 공백만 다름 — 같은 줄 안, 원천 그대로) |
| id 중복 · 형식 위반(영문 소문자·숫자·하이픈) | **0 · 0** — 시드 id 그대로(ph-/kr-…), names-by-lang 만 = `nbl-NNN`, 부위 = `area-NN`, 고민 = `con-NNN`(원천 code) |
| names-by-lang 정답 표기 240 이름 × 언어(1379항목, 허용 표기 전부) | **누락 0** |
| 시드 170 term 의 이름·aliases 전부(언어 6) | **누락 0** · proper 74 → `proper: true` 줄 74 |
| zh-Hant · yue 칸 간체 전용 글자 | **0** — OpenCC(opencc-python-reimplemented) s2t · s2tw · s2hk 셋이 모두 바꾸는 글자만 간체로 셈(唇 · 峰 · 脫 같은 이체자는 제외). 검사 중 「光采」를 「光彩」로 고침 |
| zh 칸 번체 | 0 |

## 엔진 크기 참고 (줄이지 않음 · 숫자만)

(a) 언어별 인식 목록(대표 + aliases, 중복 제거)을 줄바꿈으로 이은 글자 수 — DeepL spoken terms 한도 300자 대비

| ko | zh | zh-Hant | yue | ja | en | th |
|---|---|---|---|---|---|---|
| 3,930 (633낱말) | 4,417 (740) | 4,754 (798) | 4,414 (733) | 5,545 (763) | 9,887 (695) | 9,814 (765) |

→ 모든 언어가 300자의 13~33배.

(b) Soniox 언어쌍 context 근사 — terms(ko + 상대 언어 표기 전부 JSON 배열) + translation_terms(줄마다 `{source: ko, target: 대표}` JSON) 글자 수 — 문서 한도 약 1만 자 대비

| 쌍 | terms | translation_terms | 합 |
|---|---|---|---|
| ko↔zh | 12,391 | 25,365 | 37,756 |
| ko↔zh-Hant | 12,902 | 25,298 | 38,200 |
| ko↔yue | 12,367 | 25,290 | 37,657 |
| ko↔ja | 13,595 | 26,118 | 39,713 |
| ko↔en | 17,651 | 30,530 | 48,181 |
| ko↔th | 17,863 | 29,980 | 47,843 |

→ 쌍마다 한도의 약 3.8~4.8배. 실제 실행기 형식(역방향 translation_terms 포함 여부 등)에 따라 달라짐.

## 남은 것 · 알릴 것

- worker 칸 1606개는 사람 검토 전입니다(`made: "worker"`). 특히 고민 소분류의 의학 용어(혈관종 세부 · 흉터 형태 · 밀도모반 등)는 현지 클리닉 표기 확인이 없습니다.
- 크기가 두 엔진 한도를 크게 넘습니다. 걸러 쓸 기준(type · level · proper · from)은 줄마다 있습니다.
- 비공개 상담 자료에서는 부위 이름 49개만 옮겼습니다. 키 · 개인 정보 없음.
- 검사 스크립트(재현용): `/private/tmp/claude-501/-Users-kknaks-orca-workspaces-kknaks-profile-tongky/4a3686c2-e662-4650-b74a-ff501d35f9fc/scratchpad/check.py` · 조립 `build.py` · `merge1.py` (scratchpad — 레포에 안 넣음).
