# SPEC-013 WP-2 리포트 — 앱 걷어 내기 · 상태 한 벌

워크트리 `/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade` · base `a21c888` · 커밋 0 · push 0.
`.env` 안 고침 · 메인 체크아웃 수정 0 · 18105 · 18222 손대지 않음. 허브 stg 는 프로세스 env 로만 줬다(gold `8f65957f`).

## 0. 끝 조건 결과

| 끝 조건(SPEC §7 WP-2 · 브리프 §4) | 결과 |
|---|---|
| 줄 수 전 → 후 표 | §1 |
| S03 1 회 → `score.py` S03 기준 칸 모두 판정(na 0 · 오류 0) | §5-1 — **판정 가능 꼴 충족** — 기대 칸 32(13 기준)가 모두 판정됨 · `empty`(na) 0 · 오류 0 · 25/33 통과(fail 8 — §5-1) |
| 재현 conv 376daf T8 재생 1 회(실물) | §5-2 — **통과 꼴**: 울쎄라 · 보톡스 둘 다 t3 에 남음 · 보톡스 0 → `zero.values` |
| `uv run ruff check <만진 파일>` | §6 — 바뀐 파일 전부 통과(기존 E731 1 줄 무관) |
| `uv run pytest -q tests/` 끝에 1 회 | §6 — **678 passed · 3 skipped · 실패 0** |

## 1. 줄 수(전 `a21c888` → 후)

| 파일 | 전 | 후 | 남는 것 |
|---|---:|---:|---|
| `topics.py` | 726 | 238 | D4 적용(`apply` · 한도 밖 다시 붙이기) · `changed` · D7 `count` · D9 `add_sites` · D10 `answered` · 주제 보기 `view` · 보기 함수(`node` · `find` · `axis_items` · `focus_item` · `SLOT_OF` · `TERMINAL`) |
| `state.py` | 209 | **0**(지움) | — |
| `site_filter.py` | 56 | **0**(지움) | `prev_ok` 는 `turn_kind.py` 로 |
| `verify.py` | 321 | 360 | D1 ~ D5 · D11 · fetch · kinds(WP-1) + P2-1 · P2-2 |
| `turn_kind.py` | 70 | 60 | `prev_ok` · `prev_turn` · `talk_streak` · `prev_state` · `prev_block` |
| `turn.py` | 1,487 | 1,045 | 상태 쪽: `understand`(1차 → 받기 → D4) · `_detect`(D7 · D8 · D9) · `_pressed` · `_prev_ask`(D10) · `asked_history` |
| 상태 판단 쪽 합(`topics` + `state` + `verify` + `site_filter` + `turn_kind` + `turn.py` 상태 쪽 약 467) | **~1,850** | **~810**(`turn.py` 상태 쪽 약 150) | SPEC 예상 ~470 보다 김 — verify.py(D4 · 주석)와 topics.py(D7 · 보기)가 예상보다 큼 |
| 앱 전체(`clinic_chat` · `prompts`) | | | 22 파일 · +846 · **−2,001** |
| 시험(`tests`) | | | 33 파일 · +224 · **−2,082**(새 파일 2 개 별도) |

지운 함수(`turn.py`): `_apply` · `_viewing` · `_concern_site_targets`(HA1) · `_case_same_targets` · `_said_product_names` · `_product_named_targets` · `_split_subs` · `_product_procedures`(#20) · `_add_sites`(→ D9) · `_is_question`(HQ0) · `_clear_out_named`(→ D5 verify) · `_topic_brief` · `_prev_topic_ids` · `_info`(`shown.info`) · `targets()`(→ subjects). `topics.py` 의 `decide` · `_deepen` · `split_decide` · `pair_groups` · `undo_marker` · `widen_marker` · `info_question` · `turn_conditions` · `merge` · `holds` · `conflicts` · `withdraw` · `snap`(사진 `last`) · `Decision` 전부.

## 2. 바꾼 것 — SPEC 자리별

### 2-1. §3 걷어 냄 · §3-3 객체 142 줄 → 주제 보기

- 객체(`state.py`)를 지웠다. 매 턴 `tp.view(지금 주제, 주제 목록, asked, shown)` 로 **주제 보기**를 짓고 저장하지 않는다. 칸은 `concerns` · `sites` · `subjects`(시술 + 제품) · `focus`(고민 첫 값) · `procedures` · `concern_sites`(`plan.derive` 가 턴 지역으로 붙임) · `all_concerns`(모든 주제 고민 — `concern_sites` 재료 · D9) · `asked` · `shown`이다. 급(`state`)은 없다.
- `blanks` · `plan` · `synergy` 는 `from … import state as st` 를 `topics as st` 로만 바꿨다(같은 함수 이름). `blanks` BK5 `confirm` · `new_guess` 를 지웠다. `listing` · `sites` 의 급 거르기(`state in said/confirmed`)를 지웠다. `plan.derive` 의 `concern_sites` 는 `all_concerns` 로 짓는다(SPEC §3-3 표).
- `asked` = 대화 기록: `turn.asked_history(turns)` 가 성공 턴 장부 `consult.ask` 를 되읽는다(W-8 — 끝맺음 `ask` · `said == 0` 은 안 셈).
- `shown.synergy` = 대화 기록: 장부 `consult.shown.synergy` 를 `Conv.record` 로 되읽는다(`ledger._apply_end`). `shown.lists` · `shown.info` 는 지웠다(읽는 곳 0).
- 서버 누르기 라우트(`/c/{id}/list`)는 `Conv.consult`(객체) 대신 마지막 주제 목록에서 주제 보기를 짓는다(`server.py:217-224`).
- 패널(`render.state_view`)은 `after` · `diff` · `site_filter` · `how=view` 대신 `topics` · `active_topic` · `zero` · `understand{… ids_fixed · dropped_topics · changed}` 를 그린다.

### 2-2. §3-4 없어지는 1차 칸 소비처

| 칸 | 새로 |
|---|---|
| `kind == "talk"` | `acc.turn_kind`(D11) — 2차 안 부름 · 3차 talk 꼴(그대로) |
| `kind`(3차 `turn_kind`) | D11 값 · `jev_state.turn_kind.follow` 지움(`prompt.TURN_KIND_KEYS = (new, talk)`) |
| `unmatched` | `subjects` 빔 · 주제 목록이 앞과 같음(`changed[]` 빔) · (`out` 이거나 `kinds` 있음) · `fetch.about ≠ "topic"`(`turn._kos_block`) |
| `qy7_new` | 이번 턴 지금 주제 칸 차이가 `site` 뿐 · `concern` 빔 · QY7 선택지 섬(`turn._after`) |
| 2차 대상(`fetch_read.Ctx(targets)` · `material_read.entries_of`) | `acc.subjects` |
| 장부 턴 줄 `targets[]` | `subjects[]`(`{table, code, name}`) · 옛 칸 `targets` 에도 같은 값(옛 읽는 곳 호환) |
| `sites`(부위 거르개 · `build_walk`) | 지금 주제 `site` 코드 · 이름 |
| `withdraw` · `pairs` · `topic` · `follow_target` | 없음(1차가 주제 목록) |

### 2-3. §3-5 3차 프롬프트 14 줄 · `kos_block` 표지

- `prompts/consult.json`: 「## 상담 상태」 머리 · 설명(두 판 4 줄) 지움 · `turn_headers.consult` 지움 · 87 「상담 상태」 → 「주제」 · 150 그대로 · 246 `turn_kind.follow` 지움 · R8 · R18 · R19 지움 · R12 = 「R12. excluded 가 있으면 뺀 시술 · 제품을 빼고 말한다.」(`excluded` 문장만 남김) · R13 = SPEC §3-5 새 문장 그대로 · R22 그대로. `kos.rules` 27 → 24.
- `kos_block.cond_view`: **표지 이름으로 찾아** 지웠다(r3 P2 — 줄 번호 아님): `topic_move` · `undo` · `widen` · `pick_zero` · `list_held` · `out_pick` · `asked_pick` · `suspended` · `ask_topic` · `blocked` · `changed`. 남긴 것 = `zero{values, held}` · `topic_change`(`current` 가 앞 턴과 다름) · `excluded`(+ `country_dropped` · `hub_error` · `ask` 등 판단 아닌 칸 그대로).
- `material.consult_view` 지움 · `message_v3` 에서 「## 상담 상태」 블록 지움. `prompt.state_ready` 는 `turn_headers.consult` 를 보지 않는다.
- `pick.headers` 의 안 쓰는 키(`object` · `obj_targets` · `obj_guess` · `obj_withdrawn` · `topic_prev`)를 지우고 `prompt.PICK_HEADER_KEYS` · `PICK_HEADER_EXTRA` 에서도 뺐다(wp1 미결 2). `PICK_HEADER_OPTIONAL` 에 `names` · `pressed` · `zero_values` · `held`.
- `fetch_read.Plan` 기본값 `"targets"` → `"subjects"`(wp1 미결 3 · 뜻 같음).

### 2-4. D6 ~ D10

| D | 자리 | 꼴 |
|---|---|---|
| D6 | `turn.understand` | `dt.name_hits(kos, 이번 말)` → 1차 입력 「# 이번 말 안 명동점 이름」 줄로만(칸에 안 넣음) · 장부 `items.name_hits` |
| D7 | `topics.count` · `turn._detect` | 바뀐 주제(새 · 칸 차이)마다 ① `c` = 셈 ② 고르기 값이 둘 이상이거나 `c` = 0 이면 값별 셈 0 → `values` ③ `c` > 0 → `items = c` ④ `c` = 0 → `held` · `items` = 앞 턴 `items`(새 주제 `[]`) · 칸 그대로 ⑤ 둘 다 없으면 `zero` 안 씀. 표지는 주제 dict `zero`(다음 턴 1차 입력 `(0 · 앞 목록 k 보임)` · 「0 인 값」 줄) + 장부 `consult.zero[]` + 3차 조건 줄 `zero`(지금 주제) |
| D8 | `turn._detect` | 셈 중 허브 오류면 주제 목록 · 목록 · `changed` 를 앞 턴 그대로 · 장부 `consult.topic.hub_error` · `items.hub_error` |
| D9 | `topics.add_sites` | 지금 주제 `site` + `concern` 의 허브 부위(「직접」) · 주제 `sites` 에 쌓임 |
| D10 | `topics.answered` · `turn._prev_ask` | 앞 턴 물음 선택지 값이 이번 주제 목록(어느 주제 · 칸)에 들었나 → 장부 `consult.prev_ask.answered`(NQ5 재료) |

### 2-5. 장부 꼴(§6-1)

- `consult.topics[] = {id, conditions{site · concern · effect · procedure · product: [{table, code, name}], country, exclude}, items, sites, created_turn, zero?}` · `consult.active_topic` — 꼴 유지(1차의 `table:code` 를 gold 이름으로 풀어 옮김 · `last` 사진 지움). **매핑이 없어도 늘 적는다**(상태 한 벌).
- `consult.topic = {from, to, hub_error, understand_error}`(D1 · D8 표지) · `consult.conditions`(지금 주제) · `consult.zero`(D7) · `consult.turn_kind = {kind, from: "D11"}` · `consult.prev_ask` · `consult.shown`.
- `consult.understand` 바로 아래: `dropped` · `merged` · `ids_fixed` · `dropped_topics` · **`kept`** · **`current_fixed`** · **`changed[]`** · `visible` · `pressed`(review-wp1 P2-2 — `dropped` · `merged` 와 같은 자리). **기록 칸 등록**(SPEC §6-1 기록 칸 · P2-2): `kept`(D4 ③ 한도 밖 그대로 둔 주제 id) · `current_fixed`(D4 ⑥ 까닭 `missing` · `unknown`) · `visible`(D4 ① 보인 id) · `pressed`(1차 입력 「# 누른 것」).
- 지운 칸: `consult.after` · `diff` · `site_filter` · `follow_target` · `understand.added_from_sites` · `items.turn_conditions` · `blocked` · `pick_zero` · `ls` · `ask_topics`. `score.py` 0 줄 변경.
- `quality/run.py`(작업 폴더 `$W/quality`): `KEEP_CONSULT` 에 `"zero"` 를 더했다(SPEC §6-1). 또 `HUB_HEALTH` 가 프로세스 env `HUB_REST_URL` 이 있으면 그 허브 `/health` 를 읽게 했다 — 없으면 옛 18105 그대로(18105 GET 을 피하려고 · 측정 판 바꿈 0).

### 2-6. 같이 닫은 것

| 지적 | 처분 |
|---|---|
| review-wp1 P2-1 `topics` 없음 · list 아님 | `verify.parse` 끝에서 `UnderstandJSONError("shape")` → `call_parsed` 가 한 번 더 부름 → 또 깨지면 앞 목록(첫 턴이면 「입구 없음」). `"topics": []` 는 정상. 시험 3 |
| P2-2 표지 자리 · 이름 | §2-5 — `Accepted.records()` 를 `understand` 바로 아래에 펼침 · 기록 칸 4 등록 |
| P2-3 한도 밖 다시 붙이기 | `topics.apply` — 받은 주제 + `acc.kept` 주제(앞 턴 꼴 그대로) · 차례 `created_turn`. 시험 `test_apply_keeps_hidden_topics_and_order` |
| P2-4 깨질 시험 목록 | §4 표(파일 이름 전부) |
| P2-5 구현 해석 3 곳 | 기록: §2-3 「규칙 11 → 새 10」 = 프롬프트 「규칙 10」 · §2-3 13 행 「"targets"(두 번)」 = 문장 안 1 번 + 출력 꼴 줄 `about` 1 번 · §2-2 1 ~ 3 줄 번호 머리 없음(지금 판 꼴). 프롬프트 안 고침 |
| P2-6 D11 시험 보탬 | `test_d11_hidden_topics_do_not_count`(앞 3 · 보인 2). **기록**: 옛 장부를 이어 받는 대화는 옛 주제 칸에 `name` 표 값 · `from: product` 값이 있어 D11 이 늘 `new` 다(옮김 판) |
| P2-7 리포트 문구 | 새 id 는 「앞 주제 id(보인 것 · 안 보인 것) · **이번 턴에 지운 것**까지」 와 겹치지 않는다(앞 턴들에 지운 id 는 다시 쓰일 수 있음 · 옛 `_new_id` 와 같음) |
| r3 P2 `kos_block` 줄 범위 | 이름으로 찾아 지움(§2-3) |
| wp1 미결 2 · 3 | §2-3 |
| WP-1 퇴행 1 | `verify.py` `COUNTRIES` 의 한글 글자(「수입」)가 T17 시험(코드 안 한글 0)에 걸림 → `"수입"` 로(WP-1 에서 escape 를 풀었던 것) |

## 3. WP-1 이 넘긴 「끊기는 곳」 — 모두 이었다

`turn.py` 1차 입력 · 재호출(`call_parsed`) · `verify` 새 인자 · D5 이동 · `acc.*` 소비처 · `material_read` · 장부 · `prompt.py` 키 · `fetch_read` · `e8.py` · D7 `zero` · D6 · 누른 것(`_pressed` — `conv.viewed` 진료항목 · 폼 `viewing` 고민).

### 3-1. 행동 차이(알아 둘 것)

1. **화면 다시 보내기**: 주제 목록이 바뀐 턴(`changed[]` 비지 않음)은 2차 입구가 없어도(subjects 빔 → 「입구 없음」) `list` · `sites` 를 다시 짓는다(실행 중단 FT5 는 뺌). 1차가 「X 빼줘」 를 주제에서 빼기만 하고 subjects 를 비우면 옛 talk-거둠 갈래처럼 화면이 바뀌게.
2. **2차 입구 = subjects**: 1차가 subjects 를 비우면(예: 고민만 말한 첫 턴인데 subjects 를 안 냄) 2차 자료가 0 이고 「입구 없음」 이다. 프롬프트 새 10 「이번 답에서 설명할 대상」 그대로 따른 결과.
3. 시험 가짜 1차(`tests/v04_fixture.out`)는 옛 `targets` 를 주제 `t1` 한 칸 묶음 + `subjects` 로 옮겨 낸다(상태 없는 가짜라 「talk」 는 주제 0 으로 냄).

## 4. 시험 — 고친 것 · 지운 것

새 파일: `tests/test_v08_topic_state.py`(7 · D4 적용 · changed · D7 · D10 · 보기 · asked · 표지 이름 · D11 턴 · D1 첫 턴) · `tests/test_v06_pick_topics.py`(WP-1 17 → **20** · P2-1 · P2-2 · P2-6).

| 파일 | 시험 수 전 → 후 | 처분 · 까닭 |
|---|---:|---|
| `test_state_object.py` | 10 → 0 | **파일 지움** — 객체 갱신 · 급 · diff(객체 없음) |
| `test_v04_object.py` | 10 → 0 | **파일 지움** — 객체 · 부위 잇기 · 부위 거르개(`site_filter` 지움) |
| `test_v04_verify.py` | 8 → 0 | **파일 지움** — 옛 VF1 ~ VF12(targets · kind · follow · sites · withdraw) — 새 계약은 `test_v06_pick_topics` |
| `test_v05_topic_tuple.py` | 23 → 0 | **파일 지움** — `topics.decide`(앱 주제 판단 · 1차 몫) |
| `test_v07_spec012_topics.py` | 12 → 0 | **파일 지움** — HQ0 ~ 2 · HU1 · HL1 · HP1 · HW1 · HS2 · HA1(앱 판단 · 1차 몫 · D7 로 대체) |
| `test_v03_turn_kind.py` | 3 → 0 | **파일 지움** — follow · 잇단 talk(kind 없음) |
| `test_v05_fix_e.py` | 11 → 1 | 찢기 · pairs · 넓히기 · 바로잡기 10 지움(1차 몫) · 재료 줄임 1 남김 |
| `test_state_examples.py` | 4 → 1 | 객체 예시 셋(diff · after · how) 지움 · 시스템 글 시험은 「상담 상태」 없음으로 |
| `test_v03_fixes.py` | 7 → 3 | guess · BK5 · follow 급 4 지움 · 옛 대화 rev 3 남김 |
| `test_v03_sites.py` | 8 → 5 | T19 `_viewing`(앱이 focus 옮김) 4 지움 → 「# 누른 것」 입력 줄 시험 1 · 점 누적은 주제 목록 꼴로 |
| `test_v04_turn.py` | 10 → 8 | L5(guess) · L1(거둠만 talk) 지움 · 나머지는 새 장부 꼴 |
| `test_v05_detect.py` | 21 → 17 | `turn_conditions` · `decide` 단위 4 지움 · 턴 시험은 새 꼴 |
| `test_v07_spec012_fix2.py` | 7 → 6 | HA1 1 지움 |
| `test_v07_spec012_fix3.py` | 9 → 7 | 케이스 = 같은 말 2 지움(1차 몫) |
| `test_v07_spec012_fix4.py` | 12 → 6 | 계열 아래 케이스 2 · HS1 1 · 말한 제품 이름 3 지움(1차 몫) · D5 · `_usage_sum` 은 옮긴 자리로 |
| 그 밖 고침(수 그대로) | | `test_state_blanks` · `test_state_plan` · `test_state_synergy` · `test_v03_close` · `test_v03_frame` · `test_v03_prompt` · `test_v04_ledger` · `test_v04_material` · `test_v04_plan` · `test_v04_prompt` · `test_v04_understand` · `test_v05_ask_axis` · `test_v05_fix_a` · `test_v05_llm_block` · `test_v06_fetch_contract` · `test_v07_spec012_fetch` · `test_v07_spec012_prompt` · `test_consult_page`(퇴행 고침) · `tests/v04_fixture.py`(가짜 1차 꼴 · `view` 도우미) |

지운 시험 합: 파일 6(66) + 부분 32 = **98**. 새로 든 시험: 7 + 3 + 1 = 11.

## 5. 실물

### 5-1. S03 1 회(새 코드)

- 실행: `$W/quality/run.py --port 18263 --runs 1 --par 1 --only S03 --tag wp2-s03 --app <작업 워크트리> --ledger-dir <scratchpad>/s03-ledger`. 허브 stg 는 프로세스 env(`HUB_REST_URL` · `HUB_GOLD_MCP_URL`)로만 줬다. `meta.hub_start` = `hub_end` = gold `8f65957f`. 4 턴 모두 `done`, 턴 오류 0, 1차 오류 0. 결과 폴더: `$W/quality/out/wp2-s03-20261128-1710/`(`score.json` · `score.md` · `human.md`).
- **채점 경로 상수**(코디 답 (a) — 채점 로직 0 줄): `score.py` 와 그것이 import 하는 `build_answers.py` 가 없는 워크트리 `phub-consult-demo` 와 `$W/silver-model` 을 가리켜 못 돌았다. 상수만 바꿨다. 매핑은 같은 파일(sha `d21903f5`)이고, silver 는 허브 메인 체크아웃 `/Users/kknaks/git/PROCEDURE-HUB` `c18236e`(gold `8f65957f`)를 읽기만 했다(그 레포 수정 0).

```diff
# quality/score.py
24c24
< A = Path("/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-demo")
---
> A = Path("/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade")  # SPEC-013 WP-2 — 작업 워크트리(같은 매핑 파일)
25a26
> SILVER = Path("/Users/kknaks/git/PROCEDURE-HUB/data/medallion/silver")  # SPEC-013 WP-2 — 허브 메인 체크아웃 c18236e(gold 8f65957f · 읽기만)
93c94
<     with (W / "silver-model/silver/product.csv").open(encoding="utf-8-sig") as f:
---
>     with (SILVER / "product.csv").open(encoding="utf-8-sig") as f:
100c101
<     with (W / "silver-model/silver/procedure.csv").open(encoding="utf-8-sig") as f:
---
>     with (SILVER / "procedure.csv").open(encoding="utf-8-sig") as f:
103c104
<     with (W / "silver-model/silver/modality.csv").open(encoding="utf-8-sig") as f:
---
>     with (SILVER / "modality.csv").open(encoding="utf-8-sig") as f:
123c124
<     with (W / "silver-model/silver/package.csv").open(encoding="utf-8-sig") as f:
---
>     with (SILVER / "package.csv").open(encoding="utf-8-sig") as f:

# quality/build_answers.py(score.py 의 mix_check 가 import — 같은 상수)
30c30
< A = Path("/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-demo")
---
> A = Path("/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade")  # SPEC-013 WP-2 — 작업 워크트리(같은 매핑 파일)
```

- 판정(`score.py` 0.6 · 정답 gold `8f65957f`): 기대 칸 = 정답표 S03 T1 ~ T4 `crit` 합 32 칸(13 기준). **모두 판정됨**(`per_crit` 의 `n` ≥ 기대 · `empty` 0 · 사람 판정 0 · pending 0) → **na 0 · 오류 0**. 합계 **25 / 33**, 하위 23 = 3/4 · 24 = 4/4. 턴당 비용 $0.111.

| 기준 | 통과 / 판정 |
|---|---|
| 1 · 6 · 7 · 10 · 11 · 13 · 19 · 22 | 전부 통과(2/2 · 4/4 · 4/4 · 4/4 · 4/4 · 1/1 · 1/1 · 4/4) |
| 5 직접 말한 시술 안 빠짐 | 1/2 — T3 「빠짐 ['입꼬리:풀페이스필러']」 |
| 17 큰 주제 → 부위 나눔 | 0/2 — T2 · T3 「한 주제에 같이 [t2]」 |
| 18 나눈 주제 안 섞임 | 0/3 — T2 · T3 · T4 「t2 에 부위 2 개(눈 주변 · 입꼬리)」 |
| 20 부위마다 고른 것 기억 | 0/2 — T3 · T4 「입꼬리 주제 조건 「볼뉴머」 에 필러 없음」 |

- 턴별 주제 목록(장부 `consult.topics` · 이름만):

| T | 말 | 주제 목록(조건) | 주제 `sites`(D9) |
|---|---|---|---|
| 1 | 얼굴에 피부 탄력이 없어져서 걱정이야 | t1 = 얼굴 · 피부 탄력 저하(62) | t1 [얼굴] |
| 2 | 아 주름이 눈가 입꼬리에 잇어 | t1 · **t2 = 눈 주변 + 입꼬리 · 눈가주름 + 입꼬리주름**(45) | t2 [눈 주변, 입꼬리] |
| 3 | 아 눈가는 볼뉴머 이ㅃ고리는 필러를 맞고 싶어 | t1 · **t2 = 눈 주변 · 눈가주름 · 볼뉴머**(2) · **t3 = 입꼬리 · 입꼬리주름 · 히알루론산 필러**(6) | t2 **[눈 주변, 입꼬리]** · t3 [입꼬리] |
| 4 | 입꼬리에는 필러를 맞고 싶다니까 | 같음(current t3) | 같음 |

- **떨어진 칸의 까닭**(SPEC §6-1 기록 P2-6 몫):
  - 기준 18 · 20(T3 · T4)은 **1차가 주제를 바르게 찢었는데도** 떨어졌다. 조건 칸은 t2 = 눈가 · 볼뉴머, t3 = 입꼬리 · 필러로 갈렸다.
  - 원인은 D9 「쌓임」 이다. t2 `sites` 에 T2 에서 쌓인 입꼬리(SITE-067)가 남았다. `mix_check`(`score.py:616-625`)는 주제 `sites` 로 「한 주제 부위 둘 = 섞임」 을 본다. 기준 20 은 「입꼬리 주제」 를 `sites` 로 찾아 t2(볼뉴머)를 집는다.
  - 즉 **채점 꼴 × D9 쌓임** 탓이다. 1차 판단 탓이 아니다. → §7 미결 1(코디 결정 필요).
  - 기준 17(T2 · T3)은 T2 에서 1차가 「주름이 눈가 입꼬리에」 를 한 주제(t2)로 묶은 판단이다(1차 몫).
  - 기준 5(T3)는 입꼬리 필러 목록에 「풀페이스필러」 묶음이 빠졌다. t3 셈은 6 이다.
  - after6 대비 판정은 WP-4 몫이다(코드 탓 · 흔들림 가름 안 함).

### 5-2. 재현 conv `376daf0bd919440b` T8 재생(실물 1 회)

- 입력: 메인 장부 L311 ~ L327(T1 ~ T7 · 읽기만) · T7 뒤 주제 목록(§1-1 꼴 — t3 의 `HIFU(from: product)` 뺌 · `last` 사진 뺌) · 허브 stg(env) · health gold `8f65957f` · 목록 gold `8f65957f`.
- 1차 **1 회**(재호출 0) · 3,265 ms · 토큰 입력 2 · 캐시 읽기 21,502 · 캐시 쓰기 0 · 출력 315 · thinking 0. D7 허브 호출 4 · 허브 오류 0.
- 입력 # 주제:

```text
t3 [지금] 부위=볼(site:SITE-051), 이마(site:SITE-014) | 고민=볼처짐(concern:CON-024) | 효과=피부 타이트닝(effect:EFF-021) | 제품=울쎄라(product:PRD-400) (5)
t2 부위=사각턱(site:SITE-076) | 고민=사각턱(concern:CON-161) (8)
t1 부위=얼굴(site:SITE-007) | 효과=피부 타이트닝(effect:EFF-021) (28)
```

- 출력 원문(WP-1 실물과 같은 꼴):

```json
{"topics":[{"id":"t3","site":["site:SITE-051","site:SITE-014"],"concern":["concern:CON-024"],"effect":["effect:EFF-021"],"procedure":[],"product":["product:PRD-400","product:PRD-001"],"country":null,"exclude":[]},{"id":"t2","site":["site:SITE-076"],"concern":["concern:CON-161"],"effect":[],"procedure":[],"product":[],"country":null,"exclude":[]},{"id":"t1","site":["site:SITE-007"],"concern":[],"effect":["effect:EFF-021"],"procedure":[],"product":[],"country":null,"exclude":[]}],"current":"t3","subjects":["product:PRD-001"],"kinds":[],"out":false,"out_names":[],"fetch":{"about":"subjects","kinds":[],"scope":"branch","lineup":"none"}}
```

- 받기 · D4 · D7 뒤:

| id | 칸 | items | zero |
|---|---|---:|---|
| **t3 [지금]** | 볼 · 이마 \| 볼처짐 \| 피부 타이트닝 \| 시술 = **보톡스(modality:M1)**(D3 — PRD-001 → M1) \| 제품 = 울쎄라(PRD-400) | 5 | `values = [보톡스(modality:M1)]` · `held = false` |
| t2 | 사각턱 \| 사각턱 | 8 | — |
| t1 | 얼굴 \| 피부 타이트닝 | 28 | — |

- `current = t3` · `turn_kind = new` · `subjects = [보톡스(modality:M1)]` · `changed = [{t3 · procedure added modality:M1}]` · `merged` 2(pick · subjects).
- **판정 = 통과 꼴**: 울쎄라 · 보톡스 둘 다 t3 에 남았다. 보톡스 단독(t3 칸 · 고르기 = {M1}) 셈이 0 이라 `zero.values` 에 들었다. 고르기 합(울쎄라 ∪ 보톡스) 셈은 5 > 0 이라 D7 ③ 대로 `held = false` · `items` = 셈 결과 5 이고, 그 5 는 T7 t3 목록 5 와 **같은 진료항목**이다(울쎄라 쪽만 닿음). 브리프의 「목록은 앞 목록(held)」 은 `c` = 0 일 때의 갈래라 여기서는 서지 않는다 — SPEC D7 ③ · ④ 그대로.

## 6. 검증

```
uv run ruff check <바뀐 · 새 .py 48 파일>
→ Found 1 error: clinic_chat/consult/material.py:186 E731(lambda) — a21c888 에 이미 있던 줄(무관 · 이번 변경 줄 아님)
uv run pytest -q tests/   (WP 끝 1 회)
→ 678 passed, 3 skipped in 25.51s(실패 · 오류 0 — 이번 변경 탓 · 무관 둘 다 0)
```

- 개발 중에는 고친 시험 파일만 파일 단위로 돌렸다(전체 한 번은 위 끝 1 회).

## 7. 미결 · 넘김

0. **D9 「쌓임」 × 찢기(코디 결정 필요 · S03 기준 18 · 20 이 떨어진 까닭).**
   - 지금 구현은 SPEC D9 글 그대로다: 주제 `sites` = 앞 `sites` ∪ 이번 주제 `site` · 고민 부위.
   - 그래서 1차가 주제에서 부위를 빼도(찢어 다른 주제로 옮겨도) 그 점이 남는다.
   - 고칠 꼴(안)은 「주제 `sites` = 이번 주제 칸(`site` + `concern` 의 허브 부위)으로 다시 짓기 · 쌓지 않음」 이다. 데이터 규칙이고 새 칸 0 이다.
   - 규칙 글을 바꾸는 일이라 하지 않았다.
1. 상태 판단 쪽 줄 수 ~810 은 SPEC 예상 ~470 보다 크다(verify.py D4 · 주석 · topics.py D7 · 주제 보기). 판단 줄(말 꼴 · 낱말 · 부호)은 0 이다.
2. `consult.zero` 는 SPEC 에 한 개(`{topic, values, held}`)로 적혔지만 D7 이 「주제마다」 라 **목록**(`[{topic, values, held}]`)으로 적었다. 3차 조건 줄 `zero` 는 지금 주제 것 하나다.
3. D10 표지 자리: SPEC 「`consult.ask.answered`」 → 장부는 덧붙이기만 하는 줄이라 앞 턴 줄을 못 고친다. 이번 턴 `consult.prev_ask{…, answered}` 에 적었다.
4. T8 D3 넓히기 결과는 `modality:M1`(계열)이라 SPEC §1-2 예시 `procedure:PRC-001` 과 다르다(고침 1 결정대로 · 셈이 계열 전체로 넓음).
5. 옛 꼴 장부를 이어 받는 대화의 D11 은 늘 `new`(P2-6 기록).
6. `e5.py` · `e6.py`(옛 실측 도구)는 `consult.after` · `follow_target` 을 읽지만 손대지 않았다(SPEC §3-4 「옛 도구 · 밖」).

---

## 고침 1 — D9 쌓지 않고 다시 짓기(코디 결정 · §7 미결 0 닫음)

**결정**: 주제 `sites` = 매 턴 그 주제 칸(`site` + `concern` 의 허브 부위 「직접」)으로 다시 짓는다. 쌓지 않는다. 데이터 규칙이고 새 칸 0 이다.

| 파일 | 바꾼 것 |
|---|---|
| `clinic_chat/consult/topics.py` `add_sites` | `t["sites"] = 이번 칸에서 지은 점`(앞 `sites` 와 합치지 않음). 돌려주는 값 = 앞에 없던 점(장부 `items.sites_added`) |
| `clinic_chat/consult/turn.py` `_detect` | D9 를 **이번 턴 바뀐 주제(새 · 칸 차이) + 지금 주제** 모두에 돈다. 찢긴 앞 주제(지금 주제 아님)의 점도 다시 짓기 위해서다. 안 바뀐 주제는 앞 점 그대로다(칸이 같으니 결과가 같음) |
| `tests/test_v05_fix_a.py` | `test_add_sites_accumulates_only_kept_values` → `test_add_sites_rebuilt_from_topic_slots_not_accumulated`. 칸에서 빠진 부위 · 고민의 점이 빠진다 |
| `tests/test_v08_topic_state.py` | `test_d9_split_moves_dots_out_of_old_topic` 더함. 1차가 입을 새 주제로 옮기면 앞 주제 점에서 빠진다(7 → 8) |

**검증**(관련 시험만 · 전체 pytest 다시 안 돌림)

```
uv run ruff check clinic_chat/consult/topics.py clinic_chat/consult/turn.py tests/test_v05_fix_a.py tests/test_v08_topic_state.py → 통과
uv run pytest -q tests/test_v08_topic_state.py tests/test_v05_fix_a.py tests/test_v03_sites.py tests/test_v04_turn.py tests/test_consult_turn.py tests/test_v05_page.py tests/test_v05_detect.py → 84 passed, 1 skipped
```

**S03 1 회 다시**

- 명령: 같은 명령 · 포트 18264 · stg env · tag `wp2fix1-s03`. 결과 `$W/quality/out/wp2fix1-s03-20261128-1720/`.
- gold `8f65957f` · 4 턴 오류 0 · 기대 칸 모두 판정(`empty` 0 = na 0 · 오류 0).

| 기준 | 고침 전(`wp2-s03-…-1710`) | 고침 후(`wp2fix1-s03-…-1720`) |
|---|---:|---:|
| **18** 나눈 주제 안 섞임 | 0/3 | **2/3** — 남은 T2 = 1차가 「주름이 눈가 입꼬리에」 를 한 주제(t2)로 묶은 턴(그 주제 칸에 부위 둘 · 앱 쌓임 아님) |
| **20** 부위마다 고른 것 기억 | 0/2 | **2/2** |
| 5 직접 말한 시술 안 빠짐(기록만) | 1/2 | 2/2 — 이번 실행 T3 1차가 `필러`(계열 쪽)로 내 목록이 달라짐 · 실행 흔들림(WP-4) |
| 17 큰 주제 → 부위 나눔(기록만) | 0/2 | 1/2 — T2 묶음은 1차 몫(WP-4) |
| 합계 | 25/33 | **31/33** · 하위 23 = 3/4 · 24 = 4/4 |

- 고침 후 T3 · T4 주제 `sites`: t2 = [눈 주변] · t3 = [입꼬리]. 고침 전 t2 에는 [눈 주변, 입꼬리]가 남아 있었다.

**남은 미결**: 1 ~ 6 은 코디 결정대로 리포트 그대로 받아들인다(zero 목록 꼴 · `prev_ask` 자리 · 줄 수 ~810 등).
