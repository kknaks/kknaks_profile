# 검수 — SPEC-013 WP-2 앱 걷어 내기 · 상태 한 벌(고침 1 포함)

> 1. **판정: PASS** — P0 0 · P1 0 · P2 6.
> 2. 전수: 지운 칸 · 객체 · 옛 표지를 grep 으로 다시 찾았다(`acc.targets` · `kind` · `sites` · `withdraw` · `pairs` · `topic` · `follow_target` · `.sure` · `cst.` · `state` import · `site_filter` · `pick_zero` · `list_held` · `out_pick` · `asked_pick` · `suspended` · `topic_move` · `undo` · `widen` · `turn_conditions` · `consult_view` · 「상담 상태」). 남은 소비처는 **0** 이다(옛 실측 도구 `e5` · `e6` 은 SPEC 밖). 3차 프롬프트 14 줄 처분과 R13 새 문장은 SPEC §3-5 와 글자가 같다. `excluded` 줄도 남았다.
> 3. 결정: 앱 · 3차 프롬프트에서 말 꼴 · 낱말 · 부호로 뜻을 가르는 줄은 남은 것도 새로 생긴 것도 0 이다. 주제 보기는 저장 · 급 없이 매 턴 짓기만 한다. D9 는 쌓지 않고 매 턴 다시 짓는다.
> 4. **가장 큰 지적(P2-1)**: D10 `answered` 의 뜻이 옛 것과 달라졌다. (가) 선택지 없는 「관심」 물음(BK1)은 늘 `None` 이라 NQ5(답 안 했으면 다시 묻지 않음)가 걸리지 않는다. (나) 「들어옴」 이 아니라 어느 주제에든 「있음」 이면 참이다. 고칠 꼴: `changed[]` 의 이번 턴 새 값으로 본다(데이터만).
> 5. 검증(1 회씩): `uv run ruff check` 바뀐 · 새 .py 48 → 1 error = `material.py:186` E731(a21c888 에 이미 있던 줄 · 무관). `uv run pytest -q tests/test_v08_topic_state.py tests/test_v06_pick_topics.py` → **28 passed**. 전체 pytest · 실물 호출 · 수정 · 커밋은 모두 0 이다.

범위: `git diff a21c888`(55 파일 · +1,081 −4,086 · 새 시험 2) · `$W/quality/` 를 아카이브 `phub-consult-demo/quality` 와 비교한 diff. 기준은 SPEC-013 0.1.2 §3 · §4 D6 ~ D10 · §6-1 · §7 WP-2, `wp2-task.md` · `wp2-fix1-instructions.md` · `wp2-report.md`(고침 1 포함), `_RESUME.md` §2(D3 · D9 결정)다.

---

## 1. 전수 — SPEC §3 처분이 코드에 다 들었나

| 묶음 | 결과 | 근거 |
|---|---|---|
| §3-1 · 3-2 판단 58 행 | ✅ | `topics.py` 726 → 238. `decide` · `_deepen` · `split_decide` · `undo_marker` · `widen_marker` · `info_question` · `turn_conditions` · `snap(last)` · `Decision` 이 없다. `turn.py` 에서는 HA1 · 케이스 같은 말 · 말한 제품 이름 · 찢기 · #20 · HQ0 `_is_question` 이 없다(grep 0). 남김 10 은 D2 · D3 · D5 · D6 · D7 · D10 자리에 있다 |
| §3-3 객체 142 줄 | ✅ | `state.py` · `site_filter.py` 지움. 남은 `obj[...]`(`blanks` · `plan` · `synergy` · `listing` · `sites` · `close`)는 인자 이름만 남은 것이고, 받는 값은 주제 보기 `tp.view` 다(`turn.py:378` · `:478`). `st.` 별칭 32 곳은 모두 `topics as st` 의 보기 함수(`node` · `axis_items` · `focus_item` · `TERMINAL` 등 · `topics.py:220-238`)다. BK5 · `new_guess` · `shown.lists` · `shown.info` 지움. `asked` 는 대화 기록 `asked_history`(`turn.py:91-107`)로 옮겼다 |
| §3-4 없어지는 칸 11 자리 | ✅ | talk → `acc.turn_kind`(`turn.py:475-481`). `unmatched` → `subjects` 빔 · `not self.ch` · (`out` 이거나 `kinds`) · `about ≠ topic`(`:657-660`, SPEC 글 그대로). `qy7_new` → 칸 차이가 `site` 뿐 · `concern` 빔(`:840-848`). 2차 대상 → `acc.subjects`. 부위 거르개 → 지금 주제 `site`(`:484-485`). 장부 `targets[]` → `subjects[]`(`:1016-1019`). `fetch_read` 기본값 `subjects` · `jev_state.turn_kind.follow` 지움 |
| §3-5 3차 14 줄 | ✅ | 「## 상담 상태」 두 판 4 줄 + `turn_headers.consult` 지움. 87 「주제」 로 · 150 그대로 · 246 follow 지움 · R8 · R18 · R19 지움 · R12 = `excluded` 문장만 · R13 = SPEC 새 문장과 글자가 같다 · R22 그대로. `kos_block.cond_view` 는 표지 **이름**으로 지웠다(`kos_block.py:233-266` · r3 P2 닫음). 남은 것은 `zero` · `topic_change` · `excluded`(+ 판단 아닌 칸) |
| 옛 표지 grep | ✅ 0 | 남은 히트 `ledger.blocked`(대화 턴 한도 · 다른 뜻) · `llm/cli.py` `"blocked"`(CLI 상태) · docstring 만 |

## 2. 결정 맞음

- **말 꼴 · 낱말 · 부호 판정 0.** 추가 줄에서 `re.*` · `endswith` · `"?"` · 낱말 튜플을 스캔했다. 히트는 `NEW_ID = ^n\d+$`(id 꼴)와 주석 · 프롬프트 SPEC 원문(kinds · fetch 예시 = SPEC-011 계약 · §8 밖)뿐이다. `_is_question`(「?」 + kinds)은 지웠다.
- **주제 보기 = 매 턴 짓기 · 저장 0 · 급 0.** `tp.view`(`topics.py:202-217`)는 지금 주제 칸에서 dict 를 새로 짓는다. 장부에는 `shown.synergy`(대화 기록)만 적는다(`turn.py:1031`). `state` · `said` · `guess` 칸은 없다.
- **D9 쌓지 않음.** `add_sites` 는 `t["sites"] = 칸에서 지은 점` 으로 덮어쓴다(`topics.py:186-188`). `_detect` 는 바뀐 주제 + 지금 주제만 다시 짓는다(`turn.py:566-571`). 안 바뀐 주제는 칸이 같으니 결과도 같다. 코디 결정(`_RESUME` §2 D9 줄)과 맞다.
- D3 gold 기준 넓히기(WP-1 고침 1)는 그대로다.

## 3. 틀림 · 가장자리

| D | 결과 | 근거 |
|---|---|---|
| D4 적용 | ✅ | `apply`(`topics.py:81-99`): 있던 id 는 앞 `items` · `sites` · `created_turn` · `zero` 를 잇고, 새 id 는 빈 주제다. `kept`(한도 밖)는 앞 꼴 그대로 다시 붙인다(wp1 P2-3 닫음). 지운 주제는 빠진다. `last` 사진은 지운다 |
| D1 꼴 | ✅ | wp1 P2-1 닫음: `parse` 에서 `topics` 비-list → `shape` 오류 → 다시 부름 → 또 깨지면 앞 목록(`turn.py:466-472`) |
| D7 | ✅ | `count`(`topics.py:141-168`)가 SPEC ① ~ ⑤ 그대로다. ② 값별 셈은 고르기를 {v} 로만 바꾼다. ④ held 면 `items` 를 안 바꾼다(앞 턴 꼴 · 새 주제 `[]`). ⑤ 없으면 `zero` 를 pop 한다. 안 바뀐 주제의 `zero` 는 이어 간다. T8 재생(울쎄라 ∪ M1 = 5 · M1 단독 0 → `values`)과 맞다 |
| D8 | ✅(P2-5) | `det.errors` 면 `topics1` · `active1` · `zero` · `ch` 를 앞 턴으로 되돌린다(`turn.py:554-561`). `apply` 가 deepcopy 를 써서 `topics0` 은 안 더럽혀진다 |
| D10 | ⚠ P2-1 | — |
| D11 | ✅ | talk 면 2차 0 · `after_talk terminal = not changed`(늘 참) · 3차 talk 꼴. `test_d11_hidden_topics_do_not_count` 를 보탰다(wp1 P2-6) |
| 장부 §6-1 | ✅ | `consult.topics[]` 꼴을 지킨다(`{id, conditions{…[{table, code, name}]}, items, sites, created_turn, zero?}`) · `active_topic`. `understand` 바로 아래 `dropped` · `merged` · `ids_fixed` · `dropped_topics` · `kept` · `current_fixed` · `changed` · `visible` · `pressed`(`turn.py:996-1007` · wp1 P2-2 닫음). `score.py` 가 읽는 칸(`consult.topics[].items` · `.sites` · `active_topic` · `understand.parsed`)은 모두 있다 |
| `score.py` 판정 로직 0 줄 | ✅ | diff 는 `A` · `SILVER` 경로 상수와 csv 4 줄의 경로 바꿈뿐이다. `build_answers.py` 도 `A` 1 줄이다 |
| `quality/` 바뀐 줄 = 경로 상수뿐? | ⚠ P2-4 | `run.py` 두 곳이 경로 상수가 아니다(채점 밖) |

### P2-1 D10 `answered` 의 뜻이 옛 것과 달라졌다(BK1 · 「있음」 ≠ 「들어옴」)

- 근거:
  - 새 `topics.answered`(`topics.py:191-196`)는 선택지가 없으면 `None` 이고, 선택지 값이 이번 주제 목록 **어느 주제 · 어느 칸에든 있으면** 참이다.
  - 옛 `state.mark_answered`(a21c888 `state.py:188-205`)는 둘이 다르다. 「관심」 물음(`slot == "interest"` · BK1 · 선택지 없음)은 `subjects` 에 새 항목이 들었나로 갈랐다. 선택지 물음은 이번 턴 diff 에 든 값만 봤다.
  - 소비처는 `blanks.pick:93` 이다. `answered is False` 일 때만 NQ5(다시 묻지 않음)가 걸린다.
  - SPEC D10 글은 「물은 선택지 값이 이번 주제 목록에 **들어옴**」 이다.
- 경우:
  - (가) 「어떤 시술에 관심 있으세요?」(BK1) 뒤 손님이 딴말을 해도 `None` 이라 NQ5 가 안 걸린다. 다음 턴에 또 묻는다(옛 판은 거기서 멈춤).
  - (나) 다른 주제에 이미 있던 고민이 선택지에 섞이면 손님이 답하지 않아도 참이 된다.
- 고칠 꼴(한 줄): `answered` 는 `tp.new_values(self.ch, 지금 주제, topics1)`(이번 턴 새로 든 값)에 선택지 값이 있나로 본다. 선택지가 없는 BK1 은 그 집합에 `procedure` · `product` 값이 있나로 본다. 둘 다 데이터만이고 새 칸 0 이다.

### P2-2 지운 시험 98 가운데 2 개는 아직 사는 계약을 덮고 있었다

- 98 의 나머지는 지운 계약(객체 · 급 · kind · follow · sites · withdraw · pairs · `decide` · 찢기 · HQ/HU/HL/HP/HW/HS/HA)만 덮었다. 새 계약은 `test_v06_pick_topics`(20) · `test_v08_topic_state`(8)가 덮는다(D4 적용 · changed · D7 · D9 · D10 · D11 · D1 첫 턴 · 표지 이름).
- 예외 2 개:
  - `test_v05_topic_tuple.py::test_1123_head_click_does_not_steer_next_turn…` — 머리 누름(보기)이 다음 턴 1차 입력의 지금 주제를 바꾸지 않는다. 이 규칙은 그대로 산다(`turn.py:375` `conv.last_topics(view=False)` · `ledger.py:78-86`). 남은 시험은 0 이다(`tests/` 에서 `last_topics` · `/topic` + 다음 턴 grep 0. `test_v05_page.py:407` 은 누름 화면만 본다).
  - `test_state_object.py::test_s5_t13_ledger_rebuild_and_error_turn_not_counted` — RV9(오류 줄은 되읽기에 안 섬). 지금은 `Conv.record` 가 성공 줄의 `consult.shown` 으로만 선다(`ledger.py:249-251`). 시험은 0 이다.
- 고칠 꼴: 두 시험을 새 꼴(`understand_raw` 주제 출력 · `conv.record`)로 옮긴다. 각 몇 줄이다.

### P2-3 죽은 코드 — `turn_kind.talk_streak` · `chat_talk_max`

- 근거: #4(talk 잇단 N 번 → new)는 SPEC 처분 「지움」 이다. 그런데 `turn_kind.py:28` `talk_streak` 과 `config.py:87` `chat_talk_max` 가 남았고, 부르는 곳은 0 이다(grep). 결정 4(가볍게)에 맞춰 지운다.
- 고칠 꼴: 두 줄 묶음을 지우고 `turn_kind.py` docstring 을 맞춘다.

### P2-4 `quality/run.py` 에서 경로 상수가 아닌 두 줄(기록)

- `run.py:40-41`: `HUB_HEALTH` 가 env `HUB_REST_URL` 이 있으면 그 허브 `/health` 를 읽는다. 18105 를 피하려는 것이고 측정 gold 확인 용도는 같다. 채점에는 영향이 0 이다.
- `run.py:195-196`: `KEEP_CONSULT` 에 `"zero"` 를 더했다. SPEC §6-1 이 시킨 한 낱말이다. 같은 튜플의 `"after"` · `"follow_target"` 은 이제 늘 빈 칸이다(SPEC §6-1 「빈 값으로 남아도 됨」).
- 고칠 꼴: WP-4 실측 리포트 머리 「바뀐 판」 에 `HUB_HEALTH` env 갈래를 한 줄 적는다. 코드 고침은 없다.

### P2-5 D8 앞뒤 — `prev_ask` 가 되돌리기 전 목록으로 지어진다

- 근거: `_prev_ask()`(D10)는 `understand()` 안(`turn.py:479`)에서 `topics1`(D4 뒤)로 짓는다. D8 되돌리기(`:554-561`)는 그 뒤 `_detect` 에서 일어나고, `prev_ask` 는 다시 짓지 않는다.
- 경우: 허브 오류 턴의 `consult.prev_ask.answered` 가 버린 주제 목록을 보고 참이 될 수 있다. NQ5 갈래가 그것을 따른다.
- 고칠 꼴: D8 갈래 끝에 `self.prev_ask = self._prev_ask()` 한 줄을 더한다.

### P2-6 D9 다시 짓기 × 고민 부위 읽기 실패

- 근거: `add_sites` 는 `det.concern` 이 예외면 그 고민만 건너뛴다(`topics.py:181-185`). 쌓기를 없앤 뒤로는 허브가 한 번 흔들리면 그 고민의 점이 그 턴 화면에서 **사라진다**. 이 호출은 D8 검사(`det.errors` · `:554`) 뒤라 D8 에도 안 걸린다.
- 고칠 꼴: 예외가 난 주제는 앞 `sites` 를 그대로 둔다(그 주제만 `return` 앞에서 `t["sites"]` 를 안 덮음). D8 과 같은 뜻(허브 오류 = 바꾸지 않음)이다.

## 4. 시험

- 새로 든 시험이 덮는 것:
  - D4 적용 · 한도 밖 다시 붙이기: `test_apply_keeps_hidden_topics_and_order`
  - changed: `test_changed_records_slots_new_gone`
  - D7: `test_d7_values_held_and_items`(values · held · items)
  - D9: `test_d9_split_moves_dots_out_of_old_topic` · `test_v05_fix_a::test_add_sites_rebuilt_…`
  - D10 · 보기 · asked: `test_d10_answered_and_view_and_asked_history`
  - 표지 이름: `test_cond_view_marker_names`
  - D11 턴: `test_turns_topic_list_state_and_d11_talk`
  - D1 첫 턴: `test_turn_understand_failure_first_turn_no_topics`
  - D1 shape · D11 한도 밖: `test_v06_pick_topics` +3
- 빈 곳:
  - D8 은 `test_v05_detect.py` 에 `hub_error` 턴 시험이 남아 있어 덮인다.
  - D10 BK1(P2-1)은 덮이지 않는다.
  - 머리 누름 · RV9 는 P2-2 다.

## 5. 끝 조건 원문 대조(다시 돌리지 않음)

- **S03**: 리포트 §5-1 · 고침 1 표를 읽었다. 기대 칸이 모두 판정됐고 na 0 · 오류 0 이다. 고침 1 뒤 기준 18 = 2/3 · 20 = 2/2 · 합 31/33 이다. 남은 기준 18 T2 · 기준 17 은 1차 묶음 판단(WP-4)이다. 결과 폴더는 `$W/quality/out/wp2fix1-s03-20261128-1720/` 이다(읽지 않음 · 리포트 진술).
- **T8**: 리포트 §5-2 출력 원문이 WP-1 실물 원문과 같다. D3 → M1 · D7 `values = [M1]` · `held = false` · items 5 는 `count` ③ 갈래와 맞다. 브리프의 「held 면 앞 목록」 은 `c = 0` 갈래라 여기서는 서지 않는다는 리포트 해석이 SPEC D7 ③ · ④ 와 맞다.

## 6. 하지 않은 것 · 알림

- 코드 · 프롬프트 수정 0 · 실물 호출 0 · 커밋 0 · 전체 pytest 0 · 18105 · 18222 손대지 않음.
- ruff 는 출력 캡처 때문에 같은 명령을 한 번 더 냈다(결과 같음 · 읽기만).
- P2 에 「규칙을 더 넣어 막자」 꼴은 없다. 모두 데이터 비교 · 되돌림 · 시험 옮김 · 죽은 코드 지움이다.
- 참고(지적 아님): `jev_state.turn_kind.new` 영문 줄(`prompts/consult.json:243`)이 `prev` 의 「targets」 를 말한다. 앱이 장부 턴 줄에 옛 칸 `targets` 도 같은 값으로 쓰므로(호환) 끊김은 없다.
