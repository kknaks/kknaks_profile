# 검수 — SPEC-013 WP-1 1차 판(고침 1 포함)

> 1. **판정: PASS** — P0 0 · P1 0 · P2 7.
> 2. 계약: `pick.rules` 새 1 ~ 9 는 SPEC §2-2 와 글자가 같다(번호 머리 1 ~ 3 만 지금 판 꼴). 10 ~ 17 은 지금 문장에서 §2-3 치환 말고는 바뀐 글자가 0 이다(기계 대조).
> 3. 결정: 앱 · 프롬프트 상태 쪽에 말 꼴 · 낱말 · 부호 판정 줄이 새로 든 것은 0 이다. D3 넓히기는 gold 이름 `norm` 같음만 본다.
> 4. **가장 큰 지적(P2-1)**: 1차 출력에 `topics` 칸이 없거나 꼴이 깨지면(list 아님) D4 ② 가 보인 주제를 **모두 지운다**. 고칠 꼴: `parse` 에서 `topics` 가 list 가 아니면 D1 깨짐으로 보아 다시 부르고, 또 깨지면 앞 목록을 둔다.
> 5. 검증(각 1 회): `uv run ruff check` 바뀐 3 파일 → All checks passed! · `uv run pytest -q tests/test_v06_pick_topics.py` → **17 passed**. 실물 호출 0 · 수정 0.

범위: 워크트리 `/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade` · `git diff a21c888 -- prompts/consult.json clinic_chat/consult/understand.py clinic_chat/consult/verify.py` + 새 `tests/test_v06_pick_topics.py`. 기준은 SPEC-013 0.1.2 §1-1 · §1-2 · §2 · §2-3 · §4 D1 ~ D5 · D11 · §7 WP-1, `wp1-report.md`(고침 1 포함), `_RESUME.md` §2 다.

---

## 1. 계약 맞음

| 항목 | 결과 | 근거 |
|---|---|---|
| 새 1 ~ 9 = §2-2 글자 그대로 | ✅ | SPEC 143-151 줄과 `prompts/consult.json` `pick.rules[0..8]` 을 문자열로 비교했다. 9 줄 모두 같다. 1 ~ 3 은 SPEC 의 「1. 」 「2. 」 「3. 」 머리만 빠졌다(지금 판도 번호 없음 · P2-5) |
| 10 ~ 17 = 지금 문장 + §2-3 치환만 | ✅ | `difflib` 로 옛 규칙 11 · 12 · 20 · 20-1 ~ 20-5 와 비교했다. 차이는 번호 · 「subjects = …」 머리 · 「· kind = new」 지움 · `"targets"`→`"subjects"` · 「규칙 11」→「규칙 10」(5 곳) · 「sites 를 그대로」→「지금 주제의 site 를」 뿐이다. 새로 지은 문구는 0 이다 |
| 줄 수 28 → 17 | ✅ | `len(rules) == 17` |
| §1-1 입력 꼴 | ✅ | `understand.py:150-170` `topic_lines` 꼴은 `t3 [지금] 부위=…(site:…) \| 고민=… (5)` 이고, 아래에 `   0 인 값: …` · held `(0 · 앞 목록 k 보임)` 이 붙는다. 블록 차례는 대화 → # 주제 → # 이번 말 안 명동점 이름 → # 누른 것 → # 이번 말이다(`:222-230`). 「# 지금 객체」 는 지웠다. 「→ 이번 답 대상:」 은 `accepted.subjects`(옛 장부는 `targets` 를 읽기만 · `:171-173`)에서 짓는다. 한도는 `topics.visible_prev` 그대로다(`:143`) |
| §1-2 출력 받기 · 칸 이름 | ✅ | `verify.py:42-59` `Accepted` 칸은 `topics[]{id, site, concern, effect, procedure, product, country, exclude}` · `current` · `subjects` · `kinds` · `out` · `out_names` · `fetch` 다. 없어지는 칸(`targets` · `kind` · `sites` · `withdraw` · `pairs` · `topic` · `sure`)은 0 이다 |
| D1 | ✅ | `parse`(`verify.py:103-116`)는 끝 완결 객체를 받는다(`topics` 칸이 있는 것 · `:97`). `call_parsed`(`understand.py:310-331`)는 옛 `turn.py:453-470` 과 같은 동작이다: json 깨짐이면 한 번 더 부르고 · timeout · cli 는 다시 부르지 않고 · 토큰은 두 호출 합이고 · `retry{kind, first_raw, first_ms, ok}` 를 남긴다. 「앞 목록 그대로 · 첫 턴 입구 없음」 은 부르는 쪽(WP-2) 몫으로 `Got` docstring 에 적혀 있다 |
| D2 | ✅ | `_codes`(`:146-167`)는 gold 에 있는 값 · 칸 ↔ 표(`SLOT_TABLES` `:22-29` = §1-2 표) · 같은 값 한 번만 받는다. 표지는 `dropped[]`(why `bad_shape` · `wrong_table` · `not_in_gold` · `dup` · `bad_value`)다 |
| D3 | ✅ | `wide_index` · `_widest`(`:170-214`)는 고르기(procedure ∪ product) · exclude · subjects 에 적용된다. 표지는 `merged[]` · `dropped[why=merged]` 다 |
| D4 ① ~ ⑥ | ✅ | `_ids`(`:236-279`): ① 갱신 대상 = `visible` ② 보였는데 안 낸 주제 → `dropped_topics` ③ 안 보인 주제 → `kept`(손대지 않음) ④ 있던 id 그대로 · `n\d+` · 모르는 id · 겹친 id → 새 `t{n}`, `current` 는 `remap` 으로 따라간다 ⑤ 개수 제한 0 ⑥ `current` 가 없거나 모르면 앞 `current`, 그것이 지워졌으면 받은 목록 끝 |
| D5 | ✅ | `clear_out_named`(`:282-293`)는 옛 `turn.py:_clear_out_named`(a21c888 `:625-635`)와 글자가 같다(인자만 `kos`) |
| D11 | ✅ | `same_topics`(`:306-312`)는 앞 턴 **보인** 주제와 받은 주제를 비교한다(id · 칸 값 집합 · country · exclude · `current`). `subjects` · `kinds` 가 비고 `out` 이 false 일 때만 `talk` 다(`:353-354`). D2 로 버린 값만 다른 출력은 같은 목록으로 본다(시험 `:254-255`) |
| `fetch.about` 값 이름 | ✅(일부 WP-2) | `FETCH_ENUMS` · `FETCH_DEFAULT`(`verify.py:33-35`)는 고쳤다. `fetch_read.py:43` · `:54` 기본값 `"targets"` 는 allowed_paths 밖이라 리포트 §5 가 WP-2 로 넘겼다(뜻 영향 0 — 비교는 `== "topic"` 뿐). 맞는 처분이다 |

## 2. 결정 맞음

- **말 꼴 · 낱말 · 부호 판정 새 줄 0.** `verify.py` 의 정규식은 `NEW_ID = ^n\d+$`(id 꼴 · `:30`)과 `norm`(공백 · 소문자 · `:82-84`) 둘뿐이다. 낱말 목록 · 「?」 판정 · 어미 판정은 0 이다. `understand.py` 는 글을 짓기만 하고 판정 줄이 0 이다. 프롬프트 새 1 ~ 9 도 말 꼴 지시가 0 이다(8 은 SPEC 원문).
- **D3 넓히기는 이름 같음만 본다.** `wide_index` 는 gold 목록 `norm(it.name)` → 가장 넓은 표의 값이고(`:170-179`), 묶는 열쇠도 `norm(x["name"])` 이다(`:191`). 고민 ↔ 부위는 WIDE 밖이라 접지 않는다(시험 `:172-173`). 결정(`_RESUME` §2 · 11-28 D3 줄)과 맞다.
- 새 상태 칸은 0 이다. 다만 장부 표지 `kept` · `current_fixed` 는 SPEC 표에 없는 이름이다(P2-2).

## 3. 빠짐 · 틀림

### P2-1 `topics` 칸이 없거나 꼴이 깨지면 보인 주제를 모두 지운다

- 근거:
  - `verify.py:330-342` — `rt` 가 None 이거나 list 가 아니면 `topics = []` 가 되고, `_ids` 가 보인 주제 전부를 `dropped_topics` 로 넣는다(D4 ②).
  - `parse`(`:103-116`)는 첫 시도에서 json 이 되면 `topics` 칸이 있는지 보지 않는다. 끝 객체 찾기(`:97`)만 `topics` 를 요구해서 두 길이 어긋난다.
  - SPEC §4 D1(「깨지면 … 앞 주제 목록 그대로」) · §1-2(「꼴 검증」).
- 경우: 1차가 옛 꼴 · 잘린 꼴(`{"subjects":[…],"fetch":…}`)이나 `"topics":"…"` 를 내면, 손님 주제 목록이 한 턴에 비고 화면 · 셈이 날아간다. 옛 흐름은 더하기 위주라 이런 일이 없었다. 「목록 전체를 낸다」 계약에서 새로 생긴 위험이다.
- 고칠 꼴(한 줄): `parse` 끝에서 `if not isinstance(d.get("topics"), list): raise UnderstandJSONError("shape")`. 그러면 `call_parsed` 가 json 깨짐으로 보아 한 번 더 부르고, 또 깨지면 앞 목록을 둔다. 꼴 검사(D1)이지 뜻 규칙이 아니다. 정상 출력인 `"topics": []`(손님이 다 뺌)은 그대로 받는다. 시험 1 개를 더한다.

### P2-2 D4 표지 자리 · 이름이 SPEC 과 어긋난다

- 근거:
  - SPEC §4 D4 표지 칸은 `understand.ids_fixed[]` · `understand.dropped_topics[]` 다.
  - 구현은 `Accepted.view()`(`verify.py:73-75`)에 넣는다. 장부로 치면 `understand.accepted.ids_fixed` 다.
  - 같은 꼴의 `dropped` · `merged` 는 옛 `turn.py:1437-1438` 이 `understand` 바로 아래에 쓴다.
  - `kept`(`:58` · view 에 있음) · `current_fixed`(`:59` · as_dict 에만 있음)는 SPEC 에 없는 표지 이름이다.
- 고칠 꼴: WP-2 장부 쓰기에서 `ids_fixed` · `dropped_topics` 를 `understand` 바로 아래로 옮긴다(`dropped` · `merged` 와 같게). `kept` · `current_fixed` 는 SPEC §6-1 기록 칸에 한 줄 등록하거나 view 에서 뺀다. 리포트 §5 「끊기는 곳」 에 이 줄이 없다.

### P2-3 한도 밖 주제를 다시 붙이는 일이 「끊기는 곳」 에 없다

- 근거: `Accepted.topics` 에는 보인 주제만 있다(`verify.py:342`). 한도 밖 주제는 id 만 `kept` 에 남는다(`:265`). SPEC D4 ③(「한도 밖 주제는 그대로 둔다」)은 다음 턴 장부 주제 목록 = 받은 주제 + `kept` 주제(앞 턴 꼴 그대로 · `items` · `created_turn` 포함)여야 지켜진다.
- 고칠 꼴: 리포트 §5 표에 「WP-2: 주제 목록 = `acc.topics` + `prev_topics` 중 `acc.kept` id · 차례는 `created_turn`」 한 줄을 더한다.

### P2-4 깨질 시험 목록이 덜 적혔다

- 근거: 리포트 §3 이 적은 목록 밖에서 `tests/test_v04_prompt.py:29`(`pick["version"] == "0.6.0-draft"`)와 `:75`(rules 안 「」 인용 검사)가 바뀐 판을 본다. 이 밖에 `test_v03_prompt.py`(시스템 글) · `test_v05_llm_block.py` · `test_v07_spec012_prompt.py` · `test_v07_spec012_fix4.py` 도 `pick.rules` · `turn_message` · `verify` 를 부른다(grep). 앞 셋은 glob 「`test_v05_*` · `test_v07_*` 등」 에 들지만 `test_v04_prompt.py` · `test_v03_prompt.py` 는 이름이 빠졌다.
- 고칠 꼴: WP-2 브리프 시험 정리 목록에 두 파일을 이름으로 더한다.

### P2-5 SPEC 글과 구현 해석이 다른 세 곳(기록만 · 구현이 맞음)

1. §2-3 「규칙 11 → 새 10」 은 프롬프트에 「규칙 10」 으로 들었다. 새 줄 머리가 `10.` 이라 맞는 해석이다. 리포트 §1-1 ② 에 적혀 있다.
2. §2-3 13 행 「"targets"(두 번)」: 옛 20-1 문장 안에는 한 번뿐이다. 다른 한 번은 출력 꼴 줄 2 의 `"about":"targets"` 로 보이고, 이것도 바뀌었다.
3. §2-2 1 ~ 3 줄의 「1. 2. 3.」 머리가 빠졌다. 지금 판도 그 세 줄엔 번호가 없다.

- 고칠 꼴: SPEC 다음 판(또는 WP-2 리포트)에 「구현 해석 = 위 3 개」 한 줄을 적는다. 프롬프트는 고치지 않는다.

### P2-6 D11 — 옛 장부를 이어 받는 대화와 한도 밖 주제가 시험 밖이다

- 근거:
  - `same_topics`(`:306-312`)는 앞 턴 장부 `conditions` 와 받은 값을 집합으로 비교한다.
  - 옛 장부 주제에는 D2 가 받지 않는 값이 들어 있다: `name` 표 값(`topics.py:145-151`), #20 이 채운 `procedure:PRC-311 HIFU (from: product)`. 실제로 376daf T7 t3 에 있다(장부 L327 · 아래 §5).
  - 그래서 옛 꼴 대화를 이어 받으면 그 주제가 든 턴은 D11 `talk` 가 나오지 않는다(늘 `new`). 새 대화만 쓰면 생기지 않는다.
  - 또 시험 `test_d11_*`(`tests/test_v06_pick_topics.py:242-256`)에 한도 밖(안 보인) 주제가 있는 경우가 없다. 구현은 `vis` 로 거르고 있어(`:309`) 맞다.
- 고칠 꼴: WP-2 리포트에 「옛 장부 이어 받기 = D11 늘 new(옮김 판)」 를 적는다. 시험 `test_d11_*` 에 `prev` 3 · `visible` 2 경우를 한 줄 더한다.

### P2-7 리포트 문구 — 새 id 가 「지운 것」 과 안 겹친다는 말

- 근거: 리포트 §2 D4 는 새 id 가 「앞 주제 id(보인 것 · 안 보인 것 · 지운 것) 어느 것과도 겹치지 않는다」 고 한다. 실제 `taken = known | vis`(`verify.py:241`)는 이번 턴에 지운 것까지만 막는다. **앞 턴들에서 지운** id 는 다시 쓰일 수 있다.
- 옛 `topics._new_id`(`topics.py:253-258`)도 같은 꼴이라 퇴행은 아니다.
- 고칠 꼴: 리포트 문구를 「이번 턴에 지운 것까지」 로 고친다(코드는 그대로).

## 4. WP-2 로 넘길 끊김 — 리포트 §5 표와 실제 소비처 대조

grep: `grep -rnE '\bacc\.(kind|kind_from|targets|sites|withdraw|pairs|topic|follow_target|country|exclude|added_from_sites)\b|\.sure\b' clinic_chat` (verify.py 뺌) 외.

| 실제 소비처 | 리포트 §5 에 있나 |
|---|---|
| `turn.py:446-448` `turn_message(…, self.obj, …, topics=self._topic_brief())` · `:538` `_topic_brief`(옛 dict 꼴) | ✅ |
| `turn.py:453-470` 재호출 · `:91` `_usage_sum` | ✅ |
| `turn.py:476-478` `verify(…, obj, first_turn=…, talk_streak=…)` | ✅ |
| `turn.py:479` `_clear_out_named` | ✅ |
| `turn.py:480-484` · `:500-502` · `:563-588` · `:825-921` · `:1033` · `:1107` · `:1220-1221` · `:1438` · `:1451` (`acc.kind` · `kind_from` · `follow_target` · `targets` · `withdraw` · `country` · `exclude` · `topic` · `pairs` · `added_from_sites` · `.sure`) | ✅(「turn.py 전반」 + 칸 이름 목록) |
| `material_read.py:50` `acc.targets` | ✅ |
| `state.py:66` · `:74` · `site_filter.py:25-33` | ✅(파일째 처분 · SPEC §3-3) |
| `turn_kind.py:45` · `:60` 장부 줄 `targets` 읽기 | ✅(turn_kind.py) |
| `prompt.py:38-39` `PICK_HEADER_KEYS` `object` · `PICK_HEADER_EXTRA` `obj_*` 필수 | ✅(남긴 까닭 맞음 — 지우면 `pick = None`) |
| `fetch_read.py:43` · `:54` `"targets"` | ✅ |
| `e8.py:99` `turn_message([], cst.empty(), …)` | ✅ |
| `turn.py:1038` `vf_mod.KIND_CODES` · `:1436` `vf_mod.parsed_view` | 끊김 없음(verify.py 에 그대로 있음) |
| 장부 `understand.ids_fixed` · `dropped_topics` 자리 | ❌ → P2-2 |
| 한도 밖 `kept` 주제 다시 붙이기 | ❌ → P2-3 |
| `tests/test_v04_prompt.py` · `test_v03_prompt.py` | ❌ → P2-4 |

## 5. 실물 T8 — 원문 대조(다시 부르지 않음)

- **입력**: 메인 장부 `/Users/kknaks/git/clinic_chat/runs/consult/turns.jsonl` L327(T7 끝 줄)을 읽었다. `active_topic = t3` 이고 주제는 아래와 같다.
  - t1 = 얼굴(SITE-007) · 피부 타이트닝(EFF-021) · 28 개
  - t2 = 사각턱(SITE-076) · 사각턱(CON-161) · 8 개
  - t3 = 볼(SITE-051) · 이마(SITE-014) · 볼처짐(CON-024) · 피부 타이트닝(EFF-021) · 울쎄라(PRD-400) + `procedure:PRC-311 HIFU (from: product)` · 5 개
  - 리포트 §4 입력 블록과 같다. HIFU 를 뺀 까닭(#20 지움)도 맞다.
- **출력 → 받은 목록**(고침 1 앞): 원문 t3 `product = [PRD-400, PRD-001]` · `subjects = [product:PRD-001]` 가 리포트 표 t3 「울쎄라 · 보톡스(product:PRD-001)」 와 맞다. t1 · t2 도 원문 그대로 다시 냈다. `current = t3` · `turn_kind = new`(subjects 있음)도 코드 규칙과 맞다.
- **고침 1 재적용**: 결과는 제품 칸의 PRD-001 이 계열 `modality:M1` 이 되어 고르기 첫 칸(procedure)으로 옮겨 가고, subjects 는 제자리에서 M1 로 바뀌며, `merged` 가 둘(pick · subjects)이다. `_widest` 의 `home` 고르기(`verify.py:199-205`)와 맞다. 단 「gold 에 이름이 「보톡스」 인 M1 · PRC-001 · PRD-001 이 있다」 는 stg gold 를 다시 읽지 않아 리포트 진술로 받았다.
- 옛 흐름 T8(L329)의 `accepted.targets` 는 `concern:CON-024` · `procedure:PRC-001` · `site:SITE-051` 이다. 새 흐름은 같은 주제에 **더함**이라 결정 1 · 2 꼴과 맞다. 리포트 진술과 같다.

## 6. 하지 않은 것

- 코드 · 프롬프트 수정 0 · 실물 1차 호출 0 · 커밋 0 · 전체 pytest 0 · 18105 · 18222 손대지 않음.
- P2 에 「규칙을 더 넣어 막자」 꼴은 없다. P2-1 은 D1 꼴 검사(칸이 list 인가)일 뿐이고 뜻 판정이 아니다.
