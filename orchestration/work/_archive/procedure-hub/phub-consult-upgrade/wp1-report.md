# SPEC-013 WP-1 리포트 — 1차 판(프롬프트 · 입력 · 출력 받기 · D1 ~ D5 · D11)

워크트리 `/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade` · branch `kknaksss/phub-consult-upgrade` · base `a21c888` · 커밋 0 · push 0.

## 1. 바꾼 파일 · 줄 수

| 파일 | 전 → 후 | 바꾼 것 |
|---|---:|---|
| `prompts/consult.json` (`pick` 만) | 421 → 414 · `pick.rules` **28 → 17** | §2-2 새 1 ~ 9 문구 그대로 · 10 ~ 17 은 지금 문장 + §2-3 치환만 · `version` `0.6.0-draft` → `0.7.0-draft` · `headers` 에 `names` · `pressed` · `zero_values` · `held` 더함 · `picked` = 「→ 이번 답 대상:」 · `topic_current` = 「[지금]」 |
| `clinic_chat/consult/verify.py` | 321 → 326 | 파일 전체를 새로 씀: §1-2 출력 받기 · D1(`parse` · 끝 완결 객체 = `topics` 칸이 있는 것) · D2 · D3 · D4 · D5(`clear_out_named`) · D11 · `fetch.about` `"targets"` → `"subjects"` |
| `clinic_chat/consult/understand.py` | 265 → 331 | `turn_message` 새 입력(§1-1) · `topic_brief`(지금 + `topics.visible_prev`) · `topic_lines` 새 꼴 · `call_parsed`(D1 재호출) |
| `tests/test_v06_pick_topics.py` | 새 · 253 | 시험 16 |

- verify.py 가 SPEC 예상(~150)보다 길다. 지운 판단(kind · follow · sites · withdraw · pairs · topic)은 다 걷었고, D4(id · 갱신 대상 · current)와 주석이 새로 들었다. 몸만 따지면 판단 줄은 0 이고 칸 검사뿐이다.
- understand.py 가 늘어난 까닭: D1 재호출(`call_parsed` · `Got`)을 `turn.py:453-470` 에서 이 파일로 옮겼다(turn.py 는 WP-2 가 갈아 끼운다). `topic_brief` 도 새로 들었다.

### 1-1. 프롬프트 — 문구 결정 2 개(SPEC 해석)

1. 줄 1 ~ 3(역할 · 출력 꼴 · 「규칙」)에는 번호를 달지 않았다. 지금 판도 그 세 줄엔 번호가 없다. 4 ~ 17 은 SPEC 줄 번호를 그대로 머리에 단다(`4. 주제 = …` … `17. 부위 필터는 …`). fetch 줄도 `20.` · `20-1.` ~ `20-5.` 대신 `12.` ~ `17.` 로 다시 매겼다(SPEC: 「칸 이름 · 번호만 치환」).
2. §2-3 「규칙 11 → 새 10」 은 프롬프트 글에 「**규칙 10**」 으로 썼다. 새 줄 10 의 머리 번호가 `10.` 이라서다. 14 번 줄 안에서 다섯 번 바꿨다(표에는 세 자리만 적혀 있지만 실제 문장에는 (나) · (가) · (다) 까지 다섯 번 나온다). 13 번 줄의 `"targets"` 는 한 번이다.

## 2. 계약 — 칸 · 표지 이름(그대로)

- `Accepted`: `topics[]`(각 `{id, site, concern, effect, procedure, product, country, exclude}` · 값 = `{table, code, name}`) · `current` · `subjects` · `kinds` · `out` · `out_names` · `out_cleared` · `fetch` · `turn_kind` · `dropped[]` · `merged[]` · `ids_fixed[]` · `dropped_topics[]` · `kept[]` · `current_fixed`
- `verify(parsed, el, *, prev_topics, visible, prev_current, kos=None)`. `prev_topics` = 앞 턴 주제 전부(장부 꼴 `{id, conditions, …}`) · `visible` = 이번 입력 # 주제 에 보인 id · `kos` 가 None 이면 D5 를 건너뛴다.
- D2 칸 ↔ 표: site ← site · concern ← concern · effect ← effect · procedure ← procedure / modality / procedure_case · product ← product · exclude ← 시술 · 계열 · 케이스 · 제품 · subjects ← 목록 7 표. 버린 까닭은 `bad_shape` · `wrong_table` · `not_in_gold` · `dup` · `merged` · `bad_value`(country).
- D3: 한 주제의 procedure ∪ product(한 고르기)에서 같은 이름이면 계열 > 시술 > 제품 하나만 남긴다. exclude · subjects 에도 각각 적용한다. 고민 ↔ 부위는 접지 않는다.
- D4: 새 id 는 `t{n}` 이고, 앞 주제 id(보인 것 · 안 보인 것 · 지운 것) 어느 것과도 겹치지 않는다. 까닭은 `new`(`n\d+`) · `unknown` · `dup` 으로 적는다. `current` 가 `n1` 이거나 모르는 id 면 매긴 새 id 로 바꾼다. 없거나 모르면 앞 `current` 를 쓰고, 그것이 지워졌으면 목록 끝을 쓴다.
- D11: `subjects` · `kinds` 가 비고 `out` 이 false 이고, 받은 주제(D2 ~ D4 뒤)가 앞 턴 **보인** 주제와 id · 칸 값 집합 · `current` 까지 같으면 `talk`, 아니면 `new`.

## 3. 시험 · 검증

```
uv run ruff check clinic_chat/consult/understand.py clinic_chat/consult/verify.py tests/test_v06_pick_topics.py → All checks passed!
uv run pytest -q tests/test_v06_pick_topics.py → 16 passed in 0.21s
```

시험 16 개를 브리프 항목과 맞춰 보면 아래와 같다.
- 새 rules 꼴 · 치환: 1
- 1차 입력: 3(주제 줄 꼴 · 0 인 값 · held `(0 · 앞 목록 8 보임)` · 이름 · 누른 것 · 「# 지금 객체」 없음 / 한도 · 첫 턴 / 옛 장부 targets 읽기)
- 출력 꼴 받기: 1(끝 완결 객체 · 꼬리 조각 안 받음)
- 깨진 JSON 재호출: 2(가짜 CLI · 두 번째에 받음 · 토큰 합 / 두 번 다 깨짐 → `json` 오류 · 성한 출력은 1 회만 부름)
- 코드 버림(D2): 1
- 넓은 것 하나(D3): 1
- id 매김 · 안 낸 주제 지움 · current → 새 id: 1
- 한도 밖 그대로 · 한도보다 많이 내도 받음: 1
- current 고침(D4 ⑥): 1
- out 거둠(D5): 1
- D11 talk: 1
- `fetch.about` `subjects`: 1
- `view` 칸: 1

**전체 pytest 는 돌리지 않았다(브리프 금지).** 아래 기존 시험은 옛 1차 계약(`targets` · `kind` · `obj` 인자 · 28 줄 rules)을 보고 있어 깨질 것으로 본다. 정리는 WP-2 몫이다(SPEC §4 「시험은 같이 줄인다」): `tests/test_v04_verify.py` · `test_v04_understand.py` · `test_v04_object.py` · `test_state_object.py` · `test_v06_fetch_contract.py` · `test_v07_spec012_fix3.py` · `turn.py` 를 타는 모든 턴 시험(`test_consult_turn.py` · `test_v04_turn.py` · `test_v05_*` · `test_v07_*` 등).

## 4. 실물 1 회 — conv `376daf0bd919440b` T8

- 허브 stg 는 **프로세스 env 로만** 줬다(`HUB_REST_URL` · `HUB_GOLD_MCP_URL` · `.env` 안 고침). `CHAT_KOS_MAP=data/kos/myeongdong-mapping-20261120-v3.json` 은 그 conv 장부 `kos_map.sha`(`d21903f5…`)와 같은 파일이다.
- health gold `8f65957f` · 목록 gold `8f65957f` · 목록 994 줄.
- 입력: 메인 장부 L311 ~ L327 끝 줄(T1 ~ T7)과 T7 뒤 `consult.topics` · `active_topic = t3` 를 썼다. 주제 줄은 §1-1 예시 꼴로 맞췄다: t3 시술 칸의 `HIFU(from: product)` 는 옛 #20(제품 → 시술 칸 채움 · SPEC 지움) 값이라 뺐다. 이번 말 안 명동점 이름은 0 개(`name_hits` 0)라 그 블록이 없다. 누른 것도 없다.
- 1차 호출 **1 회**(재호출 0). 3,453 ms(api 2,253 ms) · 모델 `claude-sonnet-5-5`.
- 토큰: 입력 2 · 캐시 쓰기 21,502 · 캐시 읽기 0 · 출력 315 · thinking 0.
- 크기: 시스템 35,424 B · 메시지 3,541 B.

입력 # 주제 블록:

```text
# 주제
t3 [지금] 부위=볼(site:SITE-051), 이마(site:SITE-014) | 고민=볼처짐(concern:CON-024) | 효과=피부 타이트닝(effect:EFF-021) | 제품=울쎄라(product:PRD-400) (5)
t2 부위=사각턱(site:SITE-076) | 고민=사각턱(concern:CON-161) (8)
t1 부위=얼굴(site:SITE-007) | 효과=피부 타이트닝(effect:EFF-021) (28)
# 이번 말
응 맞아 같이 보톡스도 받자 !
```

출력 원문:

```json
{"topics":[{"id":"t3","site":["site:SITE-051","site:SITE-014"],"concern":["concern:CON-024"],"effect":["effect:EFF-021"],"procedure":[],"product":["product:PRD-400","product:PRD-001"],"country":null,"exclude":[]},{"id":"t2","site":["site:SITE-076"],"concern":["concern:CON-161"],"effect":[],"procedure":[],"product":[],"country":null,"exclude":[]},{"id":"t1","site":["site:SITE-007"],"concern":[],"effect":["effect:EFF-021"],"procedure":[],"product":[],"country":null,"exclude":[]}],"current":"t3","subjects":["product:PRD-001"],"kinds":[],"out":false,"out_names":[],"fetch":{"about":"subjects","kinds":[],"scope":"branch","lineup":"none"}}
```

받은 주제 목록(D2 ~ D5 · D11 뒤):

| id | 칸 |
|---|---|
| **t3 [지금]** | 부위 = 볼 · 이마 · 고민 = 볼처짐 · 효과 = 피부 타이트닝 · 제품 = 울쎄라(PRD-400) · **보톡스(product:PRD-001)** |
| t2 | 부위 = 사각턱 · 고민 = 사각턱 |
| t1 | 부위 = 얼굴 · 효과 = 피부 타이트닝 |

`current = t3` · `subjects = [보톡스(product:PRD-001)]` · `turn_kind = new` · `dropped` 0 · `merged` 0 · `ids_fixed` 0 · `dropped_topics` 0.

**보고 갈 점**:
- 1차는 같은 주제(t3)에 보톡스를 **더했다**. 바꾸지도 새 주제를 만들지도 않았다. 결정 1 · 2 가 바라던 꼴이다.
- 다만 보톡스를 **제품** `PRD-001` 로 골랐다. gold 에는 같은 이름 `M1`(계열) · `PRC-001`(시술)도 있고, SPEC §1-2 예시는 `procedure:PRC-001` 이다. D3 는 출처(`verify.py:215-230`)대로 **1차가 낸 값끼리만** 접는다. 그래서 하나만 내면 넓히지 못한다.
- 지운 옛 규칙 4(「같은 이름이면 가장 넓은 것 하나」)는 SPEC §2-1 이 「D3 이 그대로 함」 이라 했다. 하지만 옛 규칙 4 가 하던 「하나만 낸 값을 넓힘」 은 지금 D3 에 없다.
- 규칙을 새로 짓지 않고 질문으로 올린다(§6 미결 1). 이 차이로 t3 셈(울쎄라 ∪ 보톡스 제품 → 진료항목 수)과 2차 자료 대상이 달라진다. 셈 · 0 은 D7(WP-2)이라 이번엔 재지 않았다.

## 5. 끊기는 곳 — WP-2 로 넘김

| 자리 | 끊김 |
|---|---|
| `turn.py:446-447` | `und.turn_message(turns, obj, q, pick, s, el, topics=self._topic_brief())` → 새 꼴은 `turn_message(turns, q, pick, s, el, topics=und.topic_brief(topics0, active0, chat_topic_max, zero=…), names=…, pressed=…)` 이다(`obj` 인자 없음). |
| `turn.py:453-470` | 재호출 블록은 `und.call_parsed` 로 바꾼다(`Got.retry` = 장부 `understand.retry` 꼴 같음). `turn.py:_usage_sum` 도 understand 쪽으로 옮겼다. |
| `turn.py:476-478` | `vf_mod.verify(parsed, el, obj, first_turn=…, talk_streak=…, …)` → `verify(parsed, el, prev_topics=topics0, visible=[b["id"] for b in brief], prev_current=active0, kos=ctx.kos)`. |
| `turn.py:479` `_clear_out_named` | D5 가 `verify(kos=…)` 안으로 들어왔다 → 지운다. |
| `turn.py` 전반 · `material_read.py:50` · `state.py` · `turn_kind.py` | `acc.targets` · `kind` · `kind_from` · `sites` · `withdraw` · `follow_target` · `country` · `topic` · `exclude` · `pairs` · `added_from_sites` 가 없다(§3-4 표 그대로). `acc.turn_kind`(D11) · `acc.subjects` · `acc.topics` · `acc.current` 를 쓴다. |
| 장부 | `consult.understand.accepted` 꼴이 `Accepted.view()`(§2)로 바뀌었다. `consult.turn_kind` = `{"kind": acc.turn_kind}`. 앞 턴 「→ 이번 답 대상」 은 `accepted.subjects` 를 읽는다. 옛 장부 줄은 `accepted.targets` 로 읽는다(읽기만). |
| `prompt.py:39` `PICK_HEADER_EXTRA` | `object` · `obj_targets` · `obj_guess` · `obj_withdrawn` 을 필수로 검사한다. 그래서 `consult.json` `pick.headers` 에 이 네 키를 **안 쓰는 채로 남겼다**. 지우지 않으면 `pick = None` 이 된다. WP-2 에서 prompt.py 와 함께 지운다. `topic_prev` 도 안 쓴다. |
| `fetch_read.py:43` · `:54` | 기본값 `"targets"` 는 allowed_paths 밖이라 안 바꿨다. SPEC §2-3 은 WP-1 에서 함께 바꾸라고 했다. 뜻에는 영향이 없다: 비교는 `about == "topic"` 뿐(`:114` · `:184`)이다. 다만 `Plan.view` 장부 값에 `"targets"` 가 남을 수 있다. WP-2 에서 값 이름만 바꾼다. |
| `e8.py:99` | `turn_message([], cst.empty(), …)` → 인자만 맞춘다(§3-3). |
| D7 `zero` | `topic_brief(zero=…)` 가 `{topic, values, held}` 목록(또는 id → 표지)이나 주제 dict 의 `zero` 칸을 읽는다. 짓는 일은 WP-2(D7)다. held 면 `(n)` 자리에 `(0 · 앞 목록 k 보임)` 이 나가고, k = 그 주제 `items` 수다. |
| D6 · 누른 것 | `names` = `[h.name for h in dt.name_hits(kos, q)]` · `pressed` = 화면에서 누른 것 글(지금 `viewing` · `viewed`)을 넘기는 일은 WP-2 다. |
| 시험 | §3 의 기존 시험 파일 정리. |

## 6. 기록 칸(SPEC WP-1 끝 조건)

1. **gold 코드가 없는 명동점 이름은 주제에 못 든다.**
   - 지금은 이름 일치(NM)가 `{table: "name", code: "item:<이름>"}` 값으로 시술 칸에 든다(`topics.py:145-151`).
   - 새 흐름에서는 D2 가 gold 목록 표 · 코드만 받는다. `name` 표는 `wrong_table` 로 버리므로 이 이름은 「# 이번 말 안 명동점 이름」 입력 줄(D6)로만 1차에게 간다.
   - gold 이름이 따로 있으면 1차가 그 코드를 고를 수 있다. 예: 볼뉴머 = `PRD-422`, 소프웨이브 = `PRD-435`.
   - gold 이름이 따로 없는 이름(예: 매핑 `kos_procedure` 「눈가주름보톡스」 · 「겨드랑이다한증보톡스」)은 주제 칸 값이 될 수 없다.
   - 대략 셈(공백 지운 이름이 gold 목록 글에 들었는지): 매핑 `kos_procedure` 131 가운데 **92** 가 gold 목록 글에 없다.
2. **메인 장부 `name_hits` 턴 수**(P2-3 · `/Users/kknaks/git/clinic_chat/runs/consult/turns.jsonl` · 읽기만):
   - 끝 줄 144 턴 가운데 `items.name_hits` 칸이 있는 턴은 59 이고, **비지 않은 턴은 4** 다(볼뉴머 3 · 소프웨이브 2).
   - 주제 칸에 `name` 값이 든 턴은 5 다(주제가 이어져서).
   - 192 턴 품질 장부(after6)는 로컬에 없다 → **pending**(SPEC WP-2 칸에도 「로컬에 없음」).

## 7. 미결 · 주의

1. **D3 넓히기 범위(질문).** 1차가 같은 이름 가운데 좁은 표(제품) **하나만** 내면 D3 은 손대지 않는다. T8 의 보톡스 = `product:PRD-001` 이 그 경우다(gold 에 `M1` · `PRC-001` 도 있음).
   - 옛 규칙 4 의 「넓은 것 하나」 를 D3 이 gold 목록 기준으로 대신해야 하는가? 그렇다면 하나만 낸 값도 gold 안 같은 이름의 가장 넓은 것으로 바꾼다(데이터 규칙 · 새 칸 0).
   - 아니면 지금처럼 낸 값끼리만 접는가? 지금 구현은 출처 줄(`verify.py:215-230`)대로 **낸 값끼리만**이다.
2. 프롬프트 번호 · 「규칙 10」 표기(§1-1).
3. 줄 수: verify.py 326 줄은 SPEC 예상(~150)보다 길다. D4 와 주석이 든 몫이다.
4. 커밋 · push 0 · `.env` · `data/` 안 고침 · 메인 체크아웃 수정 0 · 18105 · 18222 포트와 프로세스는 건드리지 않았다.

---

## 고침 1 — D3 넓히기(코디 결정 · §7 미결 1 닫음)

**결정**: D3 은 **gold 목록 기준**으로 넓힌다. 1차가 같은 이름 가운데 좁은 표 하나만 내도, gold 목록에 같은 이름의 더 넓은 값이 있으면 가장 넓은 것(계열 > 시술 > 제품)으로 바꾼다. 이름 같음만 보는 데이터 규칙이고, 새 칸은 0 이다. 표지는 `understand.merged[]` · `dropped[]`(`why = merged`) 그대로다.

| 파일 | 전 → 후 | 바꾼 것 |
|---|---:|---|
| `clinic_chat/consult/verify.py` | 326 → 355 | `wide_index(el)` 더함(gold 목록 `norm(이름)` → 가장 넓은 계열 · 시술 · 제품 · 같은 표면 목록 차례 처음 것). `_widest` 고침: 낸 값끼리 접기 + gold 에 더 넓은 같은 이름이 있으면 그 값으로 바꿈 |
| `tests/test_v06_pick_topics.py` | 253 → 270 | 시험 16 → **17** |

- **값이 옮겨 가는 칸**: 넓힌 값이 그 칸의 표가 아니면 그 값을 받는 첫 칸으로 옮긴다.
  - 고르기에서 제품 칸 값이 계열 · 시술로 넓어지면 `procedure` 칸으로 간다. 시술 · 제품은 한 고르기라 셈은 같다.
  - `exclude` · `subjects` 는 그 칸이 계열 · 시술 · 제품을 다 받으므로 제자리에서 바뀐다.
- **바뀌지 않는 경우**:
  - 이름이 다르면 그대로 둔다.
  - gold 에 더 넓은 같은 이름이 없으면 그대로 둔다.
  - 고민 ↔ 부위는 접지 않는다(WIDE 표만).

**검증**

```
uv run ruff check clinic_chat/consult/verify.py tests/test_v06_pick_topics.py → All checks passed!
uv run pytest -q tests/test_v06_pick_topics.py → 17 passed in 0.82s
```

- 새 시험 `test_d3_single_narrow_value_widens_by_gold_name` 이 보는 것:
  - 제품 하나 → 계열(고르기 첫 칸으로 옮김)
  - 이름 다른 제품은 그대로
  - exclude · subjects 도 같게 넓힘
  - 시술 하나 → 계열(제자리)
  - 넓은 값 없으면 merged 0
- 앞 D3 시험의 `subjects` 기대값을 고쳤다: 시술 `ZZP-7` → 계열 `ZZM-1`(gold 기준).

**T8 다시 적용**(1차 다시 안 부름): §4 장부 출력 원문에 새 verify 만 다시 돌렸다. gold 목록은 stg 에서 다시 읽었고(`8f65957f`), 허브 env 는 프로세스로만 줬다.

| id | 칸(고침 1 뒤) |
|---|---|
| **t3 [지금]** | 부위 = 볼 · 이마 · 고민 = 볼처짐 · 효과 = 피부 타이트닝 · 시술 = **보톡스(modality:M1)** · 제품 = 울쎄라(product:PRD-400) |
| t2 | 부위 = 사각턱 · 고민 = 사각턱 |
| t1 | 부위 = 얼굴 · 효과 = 피부 타이트닝 |

- `current = t3` · `subjects = [보톡스(modality:M1)]` · `turn_kind = new`
- `merged = [{topic t3, field pick, kept modality:M1, folded [product:PRD-001]}, {field subjects, kept modality:M1, folded [product:PRD-001]}]`
- 주의: 결정대로 계열이 시술보다 넓어서 결과는 `modality:M1` 이다. SPEC §1-2 예시(`procedure:PRC-001`)와는 다르다. 보톡스 셈(D7 · WP-2)은 계열 M1 아래 진료항목 전체로 넓어진다.

**남은 미결**(그대로 · WP-2 에서 봄):
- §7 미결 2(프롬프트 번호 · 「규칙 10」 표기)
- §7 미결 3(verify.py 줄 수 · 지금 355)
- `prompt.py` `PICK_HEADER_EXTRA` 의 남은 `object` · `obj_*` 키 → WP-2
