# WP-5 리포트 — 1차 = 상담사만 · 메모 = 상품 · 시술 · 부위 세 칸 · 주제 구조 걷어 냄

> 1. **192 턴(S01 ~ S13 × 3): after6 1,400 → 2 회차 1,232 → WP-5 1,082 / 1,410.** 주제 구조를 전제한 기준 17 ~ 22 를 뺀 판(분모 1,140)은 **1,130 → 989 → 1,010** 이다. 기준 17 · 22 는 장부에 `consult.topics` 가 없어 거의 전부 fail 이다(§4-2).
> 2. **새 시나리오(S14 ~ S20 × 3): 기준선 93 → 2 회차 102 → WP-5 90 / 123.** 주제 기준을 뺀 판(분모 117)은 87 → 96 → 87 이다.
> 3. **턴당 비용: 2 회차 $0.1042 → WP-5 $0.1339(261 턴 · $34.96).** 1차는 $0.0079 → $0.0049 로 줄었다. 답 호출은 $0.0963 → $0.1290 로 늘었다. 고민이 메모에 없어 목록 · 재료가 부위 전체가 된 턴이 많아서다(§4-3).
> 4. **기준 6(실행마다 같은 목록): 192 → 129(2 회차) → 165 / 192.** 1차 토큰(턴 평균)은 입력 2 · 캐시 쓰기 1,135 · 캐시 읽기 11,157 · 출력 99 다(2 회차 2 · 1,273 · 19,464 · 279). 1차 ms 는 평균 3,644 → 2,399 · 중앙값 3,017 → 2,308 이다.
> 5. **프롬프트 `pick.rules` 18 → 7 줄**(3,673 → 647 자) · 3차 `kos.rules` 24 → 22 줄. **앱 consult 전체 8,835 → 8,401 줄**: `turn.py` 1,052 → 1,016 · `topics.py` 248 → 0(지움) · `verify.py` 360 → 228 · 새 `memo.py` 139 · `understand.py` 331 → 287.

워크트리 `/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade` · 커밋 0. `.env` · 메인 체크아웃 · 허브 레포 · `answers.json` · `score.py` · `run.py` 는 수정 0 이다. 18105 · 18222 는 손대지 않았다. 허브는 stg(gold `8f65957f`)를 프로세스 env 로만 썼다. 측정은 1 회 했고, 측정 뒤 고친 것은 0 이다.

## 0. 한 턴(새)

1. **1차(상담사)**: 입력은 대화 지금까지 · `# 상담 메모`(앞 메모 세 칸 이름) · `# 이번 말 안 명동점 이름` · `# 누른 것` · `# 이번 말` 이다. 시스템 글 = 규칙 7 줄 + 이름 목록(코드 0)이다.
   - 출력: `{"memo":{"product":[],"procedure":[],"site":[]},"ask":{"about":[],"question":""},"out":false}`
2. **앱(데이터)**: `verify.accept` 가 이름을 값으로 푼다.
   - gold 이름 · 별칭(공백 지운 글자) → 코드. 고르기 칸은 같은 이름 가장 넓은 값을 쓴다(D3 `wide_index` 재사용).
   - gold 에 없으면 명동점 이름(D6 `name_hits` · 이름 전체가 같을 때만) → 진료항목.
   - 그래도 없으면 `unresolved` 에 기록한다. `table:code` 꼴로 와도 받는다.
   - 값이 들 칸은 표가 정한다(제품 표 → product · 그 밖 → procedure · 부위 → site).
   - 셈 = `Detector.items`(시술 ∪ 제품 · 부위가 있으면 교집합)다. 0 이면 앞 목록 + `zero{values, held}` 를 둔다(`memo.count` · 옛 D7 셈 그대로).
   - 허브 오류면 앞 메모 그대로다(D8). 얼굴 점 = 메모 부위다.
   - 2차 대상 `targets` = `ask.about` 을 푼 값(표 가리지 않음)이다. 비면 메모 시술 · 제품을 쓴다. 명동점 이름 값은 매핑 `hub.procedure_codes` 로 바꾼다. 2차 입구 = `targets` + 메모 부위다.
   - 2차 종류 = 기본 묶음(`kinds` 늘 `[]` → KS6 · 안전 늘 덧붙임 그대로)이다. 가져오기 계획 = 기본값(`about` 대상 · `scope` branch · `lineup` none)이다.
   - 말만 턴: 메모(이름 · 풀린 값)가 앞과 같고, `about` · `question` 이 비고, `out` 이 거짓이면 2차를 부르지 않는다.
3. **3차**: 조건 줄 = 메모 칸 · 지금 목록 · `zero` · 축 · `question`(1차 값 그대로)이다. 물음이 있는 턴(`question` 이 빔 아님)은 지금 목록 진료항목 줄(옵션 값)을 다시 싣는다(옛 `kinds offer` 자리 · 데이터).
   - 명동점 없음 사실 줄 = 풀지 못한 메모 시술 · 제품 이름 · 풀리지 않은 `about` 이름 가운데 명동점 이름 일치 0 인 것이다.
   - `unmatched` = `about` 이 있는데 하나도 안 풀림 · 또는 `out` 이다.

## 1. 프롬프트

### 1-1. `pick.rules` 18 → 7 줄(`version` 0.7.0 → 0.8.0-draft)

1. 너는 명동점 상담사다. 상담은 손님에게 맞는 명동점 상품을 추천하고, 시술을 설명하고, 가격을 안내하는 일이다. 매 턴 대화 · 앞 상담 메모 · 이번 말을 읽고 JSON 객체 하나로만 답한다. 설명 · 코드 울타리 · 다른 글을 쓰지 않는다.
2. 출력 꼴(위 §0)
3. memo = 이번 말까지 반영한 상담 메모 전체다. 지금까지 손님이 말하거나 물은 상품(product) · 시술(procedure) · 부위(site)의 이름을 둔다. 무엇을 더하고 빼고 바꿀지는 대화 문맥으로 정하고, 바뀌지 않은 이름은 그대로 다시 낸다.
4. 이름은 손님 말이 아니라 # 이번 말 안 명동점 이름 · 아래 이름 목록에 보인 이름 그대로 쓴다. 맞는 이름이 없으면 손님 말 그대로 쓴다.
5. ask.about = 이번 말이 묻거나 설명을 바라는 대상의 이름(없으면 []). ask.question = 손님이 이번에 묻는 것 한 줄(없으면 "").
6. out = 이번 말이 명동점 상담(상품 · 시술 · 가격)으로 답할 수 없는 것을 물으면 true, 그 밖은 false.
7. # 누른 것 은 손님이 화면에서 누른 것이다. 판단 재료로 쓴다.

- 뺀 것: 셈 방법(옛 4 · 9) · 주제 · id · current(옛 5 · 5-1 · 6) · 코드 고르기(옛 7) · kinds 갈래 · (가)(나)(다)(옛 10 · 14) · fetch about · scope · lineup(옛 12 ~ 17) · out_names(옛 11) · 예시 문장. 예시 · 낱말 목록 · 말 꼴 갈래는 0 이다(`test_v09_memo` 로 확인).
- 머리 칸: `picked` · `topics` · `topic_current` · `topic_slots` · `zero_values` · `held` 를 지웠다. `memo`(`# 상담 메모`) · `memo_slots`(상품 · 시술 · 부위)를 더했다.
- 시스템 글 끝 목록 = 이름만(`## 시술` · `이름 (= 별칭)`)이다. 평균 시스템 글은 35,995 → 22,165 바이트다.

### 1-2. `kinds` — 지웠다(까닭)

grep 으로 본 쓰는 곳(옛 판)과 처분이다.

| 쓰는 곳 | 하던 일 | 처분 |
|---|---|---|
| `material_read.py:120` `kp.decide(…, acc.kinds, fetch_kinds)` | 2차가 읽을 정보 종류 | 늘 `[]` → 기본 묶음(KS6) + 안전 늘 덧붙임(HK1 그대로). 장부 `kinds`(기준 12 가 읽음)는 2차가 실제 읽은 종류로 그대로 남는다 |
| `material_read.py:114` 「범위 밖」 = out + 대상 0 + kinds 0 | 끝 상태 | `kinds` 늘 빔 → out + 대상 0 = 범위 밖 |
| `turn.py:636` `force` = 장바구니 ≥ 2 + kinds combo · same_day | 쌍 줄 다시 싣기(LC5 예외) | **없앰**(늘 거짓) — 첫 턴 뒤 쌍 줄은 다시 안 실린다 |
| `turn.py:656` `force_items` = kinds offer | 옵션 값 줄 다시 싣기 | `question` 이 빔 아님(데이터)으로 바꿈 |
| `turn.py:659` `unmatched` · `:665` `asked_kinds` | 3차 조건 줄 | `unmatched` = about 안 풀림 · out / `asked_kinds` → `question` |
| `prompt kos R23`(price_ask) · `R25`(asked_kinds) | 3차가 읽던 줄 | R23 지움 · R25 는 `question` 을 읽게 고침 |

「묻는 것」은 1차가 `ask.question` 한 칸에 적고 3차에 그대로 간다. 그래서 `kinds` 칸을 남길 까닭이 없었다. 갈래 규칙은 0 이다.

### 1-3. 3차 `kos.rules` — 없어지는 칸을 읽던 줄만(24 → 22)

- R11(topic_change)을 지웠다. R23(price_ask)도 지웠다. 가격 줄은 R20 이 그대로 말한다.
- R13 「주제 셈이 0」 → 「메모 셈이 0」 · R20 「주제 부위」 → 「메모 부위」 로 바꿨다.
- R25: `asked_kinds` → `question`(「question 이 그 묶음의 종류(부작용 · 금기 · 회복)를 묻지 않으면 먼저 꺼내지 않는다」).

## 2. 앱 — 없어지는 칸 처분표(옛 판 파일:줄 · grep)

| 칸 | 읽던 곳(옛 판) | 처분 |
|---|---|---|
| `topics` · `current` · id(D4) | `turn.py:374-377 · 454-480 · 491 · 510 · 538-581`(주제 목록 · 지금 주제 · D4 · D7 · D9) · `understand.py:132-170`(`topic_brief` · `topic_lines`) · `ledger.py:78-85 · 206-210 · 225`(`last_topics` · `topic_switch` · `topic_override`) · `server.py:142-144 · 218-221 · 244-259`(`items_of` · 리스트 라우트 · 점 누름 · `POST /topic`) · `items_view.py:209-258`(`topics_view` · `site_owner`) · `fake_turn.py:87 · 153 · 181` · `render.py:39`(STATE_KEYS) · `templates/partials/items.html`(주제 머리) · `static/consult.js:336` · `config.py` `chat_topic_max` · `.env.example` `CHAT_TOPIC_MAX` | **걷어 냄.** 상태 = `consult.memo` 한 벌(`memo.last` 가 마지막 성공 줄에서 되읽음) · 화면 = `items_view.view(메모 목록 · 메모 부위)` 하나 · 주제 머리 · 머리 누름 라우트 · 장부 `topic_switch` 줄 · 설정 지움 |
| concern · effect · country · exclude 칸 | `topics.py` 전부 · `kos_block.cond_view:246-256`(country · prev_topics · topic_change) | 메모에 없음(칸 0). `cond_view` 는 메모 세 칸만 |
| 주제 보기(`topics.view`) | `blanks.py` · `plan.py` · `synergy.py`(import `topics as st`) · `turn.py:377 · 478 · 557` · `server.py:221` | `memo.view` 로 바꿈(받는 함수 쪽 칸 이름 그대로). **고민 칸이 비어 고민 기반 조회 · 리스트 묶음 ② · 시너지 · BK3 · BK4 는 턴에서 서지 않는다**(코드는 남김 — §2-1) |
| D7 · D9 | `topics.count` · `topics.add_sites` · `turn.py:552-581` | D7 셈 = `memo.count`(같은 셈 · 주제마다 → 메모 하나) · D9(고민 허브 부위 점) 지움 → 점 = 메모 부위 |
| `subjects` | `material_read.py:50` · `turn.py:730`(fetch 대상) · `turn.py:1020`(턴 줄) · `understand.py:172`(앞 답 대상 줄) · `kos_block` unmatched | 앱이 짓는 `targets`(about · 비면 메모)로. 턴 줄 `subjects[]` 칸 이름은 남김(= 2차 대상 · 옛 읽는 곳 호환). 1차 입력의 「→ 이번 답 대상」 줄은 지움 |
| `kinds` | §1-2 표 | 지움(1차 칸 0) |
| `fetch`(about · scope · lineup · kinds) | `verify.fetch_of` · `turn.py:723-749`(`fetch_cut` · `fetch_view`) · `material_read.py:119` | 1차 칸 0 · `fr_mod.Plan.of(None)` 기본값으로만 돈다. 앱 판정 `fetch.kinds` = 2차가 읽은 종류(R15 그대로) |
| `out_names` · D5 `out_cleared` | `verify.clear_out_named` · `turn.py:668` · `kos_block` absent | 지움. 명동점 없음 사실 줄은 `unresolved`(시술 · 제품) · 안 풀린 about 이름에서 |
| `out` | `material_read.py:114 · 123` | 남김(1차 칸) |
| 장부 `consult.topics` · `active_topic` · `topic` · `conditions` · `zero` · `understand.dropped/merged/ids_fixed/dropped_topics/kept/current_fixed/visible` | `turn.py:1039-1043` · `understand_view` | `consult.memo{product, procedure, site, conditions, items, sites, zero, unresolved}` · `consult.memo_flags{hub_error, understand_error}` · `understand.accepted{memo, conditions, unresolved, about, targets, question, out, turn_kind}` · `understand.changed`(칸마다 이름 차이) |

- **끝 조건**: 새 판 `grep -rnE 'last_topics|topic_override|topics_view|site_owner|active_topic|"topics"|acc\.subjects|out_names|acc\.fetch|topic_switch|chat_topic_max|import topics' clinic_chat` 은 0 건이다(남은 한 줄은 `cond_view(` 부름의 `question=` · 칸 이름 아님).
- 남은 이름(소비처 아님): 턴 줄 `subjects` = 2차 대상 · `Accepted.kinds` = 늘 `[]`(2차 기본 묶음 입력) · `fetch_read.Plan` 기본값.

### 2-1. 남긴 것 · 까닭

- `plan.py` · `listing.py`(묶음 ②) · `synergy.py` · `blanks.py` 의 고민 갈래 · `sites.py` · `close.synergy_empty` 를 남겼다.
  - 메모 보기를 받아 돌고, 고민이 늘 비니 빈 결과를 낸다. 묶음 ①(관심 대상) · BK2(대상의 고민 묻기) · 축 질문은 지금도 선다.
  - 걷어 내기는 0.2 리스트 · 시너지 · 빈 칸 체계 전체를 지우는 일이라 이번 범위(주제 구조)보다 넓다. 다음 일로 둔다.
- `memo.view` 의 칸 이름(`concerns` · `sites` · `subjects` · `focus`)은 받는 함수 쪽을 바꾸지 않으려고 옛 이름 그대로다(저장 0).
- `detect.py` 의 concern · effect · country · exclude 셈은 남겼다. 셈 함수 하나가 칸을 다 받고, 메모는 세 칸만 넘긴다.

### 2-2. 줄 수(앞 → 뒤)

| 파일 | 앞 | 뒤 |
|---|---:|---:|
| consult 전체(`*.py`) | 8,835 | **8,401** |
| `turn.py` | 1,052 | 1,016 |
| `topics.py` | 248 | 0(지움) |
| `memo.py`(새) | — | 139 |
| `verify.py` | 360 | 228 |
| `understand.py` | 331 | 287 |
| `items_view.py` · `server.py` · `ledger.py` · `fake_turn.py` · `kos_block.py` | 266 · 345 · 280 · 187 · 268 | 215 · 329 · 264 · 164 · 263 |
| `templates/partials/items.html` | 55 | 31 |

### 2-3. 시험

- **지운 계약 시험**:
  - 파일 둘: `test_v06_pick_topics.py`(20 · 주제 1차 출력 · D2 ~ D5) · `test_v08_topic_state.py`(11 · D4 · D7 · D9 · D10 · 주제 보기).
  - 함수 33개:
    - 주제 · 점 쌓임: `test_v05_fix_a` 4
    - 주제 머리 · 머리 누름 · `CHAT_TOPIC_MAX`: `test_v05_page` 4
    - 1차 fetch 계약 · 규칙 20 줄: `test_v06_fetch_contract` 4
    - out_names · D5 · 옛 pick 규칙: `test_v07_spec012_fix3` 1 · `fix4` 3 · `_prompt` 1
    - kinds 로 쌍 줄 다시: `test_v07_spec012_fetch` 1
    - 고민 기반 리스트 · 시너지 · 고민 점(턴 시험): `test_state_list` 2 · `test_state_plan` 1 · `test_state_synergy` 4 · `test_v03_list` 2 · `test_v03_sites` 2 · `test_v04_plan` 2 · `test_v04_turn` 4
    - 주제 블록: `test_v05_detect` 1
- **새 꼴로 고친 시험**:
  - `v04_fixture.out()` → `{memo, ask, out}` 꼴 · `view()` 는 함수 시험용 dict 를 직접 짓는다.
  - 고친 파일: `test_v05_detect`(메모 목록 · 재시작 · 메모 블록 · D8) · `test_v05_llm_block`(조건 줄 · 규칙 22) · `test_v04_turn` · `test_v04_ledger` · `test_v04_understand` · `test_v04_material` · `test_consult_turn` · `test_v03_frame` · `test_v04_prompt` · `test_v06_fetch_contract`(parse) · `test_v07_spec012_*`.
- **새 시험** `tests/test_v09_memo.py` 13 개:
  - 규칙 ≤ 10 줄 · 계산 낱말 0 · 이름 목록 코드 0
  - 이름 풀이(별칭 · 공백 · 넓은 값 · 표가 칸을 정함 · 명동점 이름 · 풀지 못함 · 코드 꼴)
  - targets(about · 비면 메모) · 말만 턴
  - 셈 0 · held · 장부 되읽기(오류 턴 건너뜀)
  - answered · changed · 1차 입력 메모 블록
- **끝 1 회**: `uv run pytest -q tests/` → **632 passed · 3 skipped**. 바꾼 파일 `ruff check` 는 통과다.

## 3. 측정 조건

- 명령은 2 회차와 같다: `run.py --port 18268 --runs 3 --par 4 --tag wp5-after --app <워크트리> --app-commit a21c888+wp5 --ledger-dir <scratchpad>/wp5/after-ledger`(env `HUB_REST_URL` · `HUB_GOLD_MCP_URL` = stg).
- 결과는 `out/wp5-after-20261129-1746`(261 턴 · 턴 오류 0 · 1차 다시 부르기 0)이다.
- 채점은 `score.py` 0.6 · `answers.json` 지금 판(고치지 않음)으로 했다. 비교 스크립트는 `scratchpad/wp5/compare5.py` · `compare5.json` 이다.
- 측정 앞에 S14 × 1 실행 점검(`out/wp5-smoke-20261129-1746` · 2 턴)을 한 번 돌렸다. 새 길이 실물 CLI · stg 에서 도는지만 봤고, 회차 · 채점에는 넣지 않았다.

## 4. 결과

### 4-1. 192 턴 — 기준별(after6 · 2 회차 · WP-5)

| # | 기준 | after6 | 2 회차 | **WP-5** |
|---|---|---|---|---|
| 1 | 의도 → 맞는 진료항목 | 159/159 | 123/159 | 106/159 |
| 2 | 말 바꾸면 원래로 | 15/15 | 13/15 | 3/15 ⚑ |
| 3 | 좁히기 · 넓히기 | 15/15 | 9/15 | 11/15 |
| 4 | 부위만 말할 때 거름 | 15/15 | 14/15 | 12/15 |
| 5 | 직접 말한 시술 안 빠짐 | 48/48 | 37/48 | **45/48** |
| 6 | 실행마다 같은 목록 | 192/192 | 129/192 | **165/192** |
| 7 | 얼굴 점 = 목록 | 120/120 | 107/120 | 99/120 |
| 8 | 물은 것에 답 | 59/60 | 57/60 | 56/60 |
| 9 | 지어내지 않음 | 39/39 | 39/39 | 39/39 |
| 10 | 모르면 돌려 말함 | 191/192 | 187/192 | 191/192 |
| 11 | 메모 · 내부 사정 안 읽음 | 185/192 | 186/192 | 191/192 |
| 12 | 안전 안 빠뜨림 | 15/15 | 15/15 | 15/15 |
| 13 | 명동점 기준 | 48/48 | 48/48 | 48/48 |
| 14 | 가격 · 회차 = 매핑 값 | 12/12 | 7/12 | **11/12** |
| 16 | 되풀이 안 함 | 17/18 | 18/18 | 18/18 |
| 17 | 큰 주제 → 부위 나눔 ⚑ | 39/39 | 31/39 | 0/39 |
| 18 | 나눈 주제 안 섞임 ⚑ | 60/60 | 52/60 | 48/60 |
| 19 | 부위 사이 오감 ⚑ | 12/12 | 11/12 | 9/12 |
| 20 | 부위마다 고른 것 기억 ⚑ | 15/15 | 13/15 | 6/15 |
| 21 | 큰 주제로 오면 전체 ⚑ | 9/9 | 6/9 | 6/9 |
| 22 | 주제 표시 = 점 ⚑ | 135/135 | 130/135 | 3/135 |
| 23 | (하위) 안 물은 안전 | 173/177 | 175/176 | 169/177 |
| 24 | (하위) 안 물은 같은 날 줄 | 176/192 | 186/191 | 191/192 |
| | **합계 1 ~ 22** | **1,400** | **1,232** | **1,082 / 1,410** |
| | **17 ~ 22 뺀 합계** | 1,130 / 1,140 | 989 / 1,140 | **1,010 / 1,140** |

- 시나리오(2 회차 → WP-5):
  - 오름: S07 63 → **87/87**
  - 내림: S01 141 → 117 · S02 59 → 54 · S03 85 → 66 · S04 148 → 114 · S05 73 → 69 · S06 72 → 63 · S08 66 → 59 · S09 84 → 81 · S10 103 → 76 · S11 113 → 101 · S12 115 → 109 · S13 110 → 86

### 4-2. 정답 · 채점이 주제 구조를 전제한 기준(고치지 않음 · 따로)

| 기준 | 전제 | WP-5 192 판 | 대표 까닭(채점 글) |
|---|---|---|---|
| 17 | 장부 `consult.topics[].sites` · `active_topic`(부위마다 주제 하나 · 새 주제 id) | 0/39 | 「주제 부위 None」 33 · 「주제 없음 [눈 주변, 입꼬리]」 6 |
| 18 | 주제마다 부위 하나 · 그 주제 `items` 섞임 | 48/60 | 「팔자주름 주제 없음」 12 |
| 19 | `active_topic` 이 앞 턴 그 부위 주제 id | 9/12 | 「주제 None 가 앞 턴 입꼬리 주제 아님」 3 |
| 20 | `topic_with(topics, 부위)` 의 시술 · 제품 칸 | 6/15 | 「눈 주변 주제 없음 · 입꼬리 주제 없음」 9 |
| 21 | `active_topic` = 기대 턴 주제 + 목록 | 6/9 | (주제 비교는 None = None 로 통과 · 실패 3 = 목록 빠짐 20 묶음) |
| 22 | 화면 주제 머리 · 「지금 주제 부위」 = 강조 점 | 3/135 | 「강조 점 [얼굴] ≠ 지금 주제 부위 []」 39 등 |
| 2 의 `items_same` · `cond_keep` 갈래 | `topic_with` · 지금 주제 조건 칸 | 2 의 fail 12 가운데 6 | 「팔자주름 주제 없음」 6 |
| 5 의 `remember` 갈래 | `topic_with` | 0(fail 없음) | — |

- 새 시나리오 판에서 주제 기준은 S19 T3 기준 20(「사각턱 주제 없음」 3/3 fail)과 기준 18(3/3 통과)이다.
- 이 칸들은 메모 구조로는 서지 않는다. 기준 · 정답을 메모 꼴로 고칠지는 사용자 결정이다.

### 4-3. 무엇이 달라졌나(1차 원문 · 사실 · r1)

- **고민이 메모에 없어 목록이 부위 전체가 된다.**
  - S02 T1 「요즘 피부 탄력이 저하 되서 고민이야」 → `memo` 세 칸 빔 · `ask.about ["피부 탄력 저하"]` → 목록 0(기준 1 fail).
  - S02 T2 「얼굴에」 → `site ["얼굴"]` → 목록 220(얼굴 전부).
  - S13 T1 「얼굴 타이트닝을 받아야 하는데…」 → `site ["얼굴"]` · about 「피부 타이트닝」 → 220 이다.
  - 옛 판은 고민 칸이 좁혔다. 이제 고민은 `about`(2차 자료)에만 든다.
- **부위가 쌓여 큰 부위가 목록을 덮는다.**
  - S04 T2 「입꼬리에는 어떤 시술들이 잇어 ? 주름이 고민이야」 → `site ["얼굴","입꼬리"]` → 220(얼굴이 입꼬리를 품음 · 기준 1 · 4 fail).
  - T3 ~ T6 은 `site` 가 얼굴 · 입꼬리 · 미간 · 눈 주변으로 쌓이고, 시술 칸은 보톡스 · 고주파 · 히알루론산 필러 · 써마지로 쌓인다. 목록은 그 합(77 ~ 98)이다. 부위마다 고른 것이 나뉘지 않는다(기준 1 · 20).
- **0 이면 앞 목록이 남는다.**
  - S10 T3 「턱이 이중턱이라고」 → `procedure ["턱보톡스"]` · `site ["턱밑"]` → 0 → held(앞 목록 5) · `zero` = 사각턱보톡스.
  - T4 · T5 는 부위가 늘어도 같은 held 다(기준 1 · 7 fail).
- **나아진 곳.** S07(「울쎄라가 머야」 꼴)은 87/87 이다. 2 회차에 질문 턴이 주제를 안 만들어 목록이 비던 꼴이 사라졌다. 기준 5 · 6 · 14 도 올랐다.
- **비용.** 답 호출 평균 $0.0963 → $0.1290 이다. 부위만 든 메모(얼굴 220 목록 · 2차 입구 = 부위)로 재료 · 목록 줄이 커진 턴이 있고, 물음 턴마다 옵션 줄을 다시 싣는다. `material_size.shrink` 는 23 턴(2 회차 37)이다.

### 4-4. 새 시나리오(S14 ~ S20 × 3)

| 기준 | 기준선 a21c888 | 2 회차 | WP-5 |
|---|---:|---:|---:|
| 1 | 6/24 | 15/24 | **18/24** |
| 2 | 0/3 | 3/3 | 0/3 |
| 5 | 6/15 | 9/15 | **15/15** |
| 6 | 69/69 | 63/69 | 48/69 |
| 8 · 12 · 18 | 3/3 각 | 같음 | 같음 |
| 20 ⚑ | 3/3 | 3/3 | 0/3 |
| 23 · 24(하위) | 60/64 · 61/67 | 66/66 · 55/69 | 66/66 · 64/69 |
| **합계 1 ~ 22** | **93** | **102** | **90 / 123** |

| S | 2 회차 | WP-5 |
|---|---:|---:|
| S14 | 12/12 | 9/12 |
| S15 | 27/45 | **33/45** |
| S16 | 12/12 | 12/12 |
| S17 | 15/15 | 9/15 |
| S18 | 12/12 | 9/12 |
| S19 | 15/15 | 12/15(기준 20 ⚑) |
| S20 | 9/12 | 6/12 |

### 4-5. 기록

| | 2 회차(261) | **WP-5(261)** |
|---|---:|---:|
| 턴당 비용 | $0.1042 | **$0.1339** |
| 1차 · 답 호출 평균 비용 | $0.0079 · $0.0963 | $0.0049 · $0.1290 |
| 1차 입력 · 캐시 쓰기 · 캐시 읽기 · 출력 | 2 · 1,273 · 19,464 · 279 | **2 · 1,135 · 11,157 · 99** |
| 1차 ms 평균 · 중앙값 | 3,644 · 3,017 | **2,399 · 2,308** |
| 1차 시스템 · 메시지 바이트(평균) | 35,995 · 1,760 | 22,165 · 1,406 |
| 턴당 허브 호출 | 3.07 | 2.20 |
| 기준 6(192 판) | 129/192 | **165/192** |
| 메모 세 칸 빈 턴 · `about` 빈 턴 · `question` 빈 턴 | — | 3 · 33 · 29 |
| `unresolved` 든 턴 | — | 4(이름 4) |
| 0 → held 턴 | — | 21 |
| 말만 턴(2차 안 부름) · out 참 | — | 6 · 3 |
| shrink 턴 · 턴 오류 · 1차 다시 부르기 | 37 · 1 · 0 | 23 · 0 · 0 |

## 5. 산출 · 하지 않은 것

- **앱**:
  - 새 `clinic_chat/consult/memo.py` · 지움 `topics.py`
  - 고침: `verify.py` · `understand.py` · `turn.py` · `kos_block.py` · `material_read.py` · `server.py` · `ledger.py` · `render.py` · `items_view.py` · `fake_turn.py` · `prompt.py` · `blanks.py` · `plan.py` · `synergy.py`(import 한 줄) · `config.py` · `templates/partials/items.html` · `static/consult.js` · `.env.example` · `prompts/consult.json`
- **시험**: `tests/test_v09_memo.py`(새) · §2-3 목록
- **작업 폴더**: `quality/out/wp5-after-20261129-1746`(+ `score.json` · `score.md` · `human.md`) · `quality/out/wp5-smoke-20261129-1746`(점검만) · 이 리포트
- **하지 않은 것**:
  - 측정 뒤 고침 0 · 채점 · 정답 · `run.py` 고침 0
  - 고민 기반 리스트 · 시너지 · 빈 칸 코드 걷어 내기(§2-1)
  - 주제 전제 기준의 메모 꼴 정답(§4-2 — 사용자 결정)
