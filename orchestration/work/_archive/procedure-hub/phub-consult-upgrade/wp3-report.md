# WP-2 P2 닫기 + SPEC-013 WP-3 리포트 — 새 시나리오 정답

워크트리 `/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade` · 커밋 0. `.env` · 메인 체크아웃 · 허브 레포는 수정 0 이고 18105 · 18222 는 손대지 않았다. 허브는 stg(gold `8f65957f`)만 썼다.

## 1. WP-2 검수 P2 닫음(`review-wp2.md` · P2 6)

| P2 | 처분 | 자리 |
|---|---|---|
| **P2-1** D10 `answered` | 검수 고칠 꼴대로 고쳤다. `answered(prev_ask, new)` 의 `new` = `tp.new_values(self.ch, 지금 주제, topics1)`(이번 턴 지금 주제에 새로 든 값 · 데이터만). 선택지 물음은 선택지 값이 `new` 에 있으면 참이다(이미 있던 값은 「들어옴」 아님). 선택지 없는 BK1 「관심」 은 `new` 에 시술 · 계열 · 케이스 · 제품 값이 있으면 참, 없으면 거짓(→ NQ5 가 걸림) | `topics.py` `answered` · `PICK_TABLES` · `turn.py` `_prev_ask` |
| **P2-2** 지운 시험 2 | 새 꼴로 되살렸다. `test_head_click_does_not_steer_next_turn`(머리 누름 뒤 다음 턴 1차 입력 지금 주제 = 대화 주제 t2 · 누른 t1 아님)과 `test_ledger_rebuild_record_and_error_turn_not_counted`(되읽기 = 주제 목록 · `Conv.record` 는 성공 줄만 · RV9) | `tests/test_v08_topic_state.py` |
| **P2-3** 죽은 코드 | `turn_kind.talk_streak` 지움 · `config.chat_talk_max` 지움 · docstring 맞춤 · `.env.example` 의 `CHAT_TALK_MAX=` 줄 · `README.md` 표 한 줄 지움 · `test_v03_start` 기본값 시험에서 뺌(없음을 확인) | `turn_kind.py` · `config.py` · `.env.example` · `README.md` · `tests/test_v03_start.py` |
| **P2-4** `run.py` 경로 상수 밖 두 줄 | 검수 고칠 꼴대로 코드는 그대로 두고 **WP-4 실측 리포트 머리 「바뀐 판」 에 적을 줄**로 넘긴다: ① `HUB_HEALTH` 는 env `HUB_REST_URL` 이 있으면 그 허브 `/health`(채점 영향 0) ② `KEEP_CONSULT` 에 `"zero"`(SPEC §6-1 · `after` · `follow_target` 은 늘 빈 칸) | 코드 고침 0 |
| **P2-5** D8 앞뒤 `prev_ask` | D8 되돌림 갈래 끝에서 `self.prev_ask = self._prev_ask()` 를 다시 짓는다(되돌린 목록 · 빈 `changed` 로) | `turn.py` `_detect` |
| **P2-6** D9 × 고민 부위 읽기 실패 | 고민 부위를 못 읽은 주제는 `sites` 를 덮지 않는다(앞 점 그대로 · D8 과 같은 뜻). 시험 `test_d9_concern_read_error_keeps_previous_dots` | `topics.py` `add_sites` |

- 코디 결정이 필요한 P2 는 없었다(모두 검수 고칠 꼴 그대로 · 말 꼴 규칙 0 · 새 칸 0).
- 검증(관련 시험만 1 회):

```
uv run ruff check topics.py turn.py turn_kind.py config.py tests/test_v08_topic_state.py tests/test_v03_start.py → 통과
uv run pytest -q tests/test_v08_topic_state.py tests/test_v03_start.py tests/test_v04_turn.py tests/test_state_blanks.py tests/test_v05_fix_a.py tests/test_v05_detect.py tests/test_v06_pick_topics.py → 78 passed
(그 뒤 P2-6 시험을 더해 tests/test_v08_topic_state.py → 11 passed)
```

## 2. WP-3 새 시나리오 정답

### 2-1. 시나리오(`$W/quality/scenarios.json`)

- 13 시나리오 · 64 말 → **20 시나리오 · 87 말**(+7 시나리오 · +23 말). 기존 13 시나리오는 글자가 같다(JSON 비교).

| S | 말 수 | 말 |
|---|---:|---|
| S14 | 2 | 보톡스 맞고 싶어 / 필러도 같이 받고 싶어 |
| S15 | **10** | 장부 conv `376daf0bd919440b` T1 ~ T10 그대로(메인 장부 L311 ~ L333 시작 줄 · 오타 그대로): 얼굴 타이트닝을 받고 싶어 / 니들 rf가 뭐야 ? / 시술 원리를 알려줘 / 아니 그럼 사각턱에는 뭘해야해 ? / 아 얼굴 타이트닝이 궁금한게 볼이랑 이마에 너무 쳐져서 / 아 울쎌라로 받을레 ! 어떤게 잇어 ?> / 볼 이마에 울쎄라 받는다고! / 응 맞아 같이 보톡스도 받자 ! / **볼 이마 에 보톡스 울쎄라 받는다닉 ㅏ** / **응 보톡스 진료항목은 왜 안보이냐고** |
| S16 | 2 | 볼이 처져서 고민이야 / 울쎄라도 같이 받고 싶어 |
| S17 | 2 | 볼처짐에 울쎄라 받고 싶어 / 보톡스 부작용 알려줘 |
| S18 | 2 | 보톡스 맞고 싶어 / 필러도 같이 받으면 효과는 어때? |
| S19 | 3 | 사각턱에 보톡스 맞고 싶어 / 볼처짐도 고민이야 / 아까 사각턱 보톡스도 같이 받을래 |
| S20 | 2 | 볼처짐에 울쎄라 받고 싶어 / 울쎄라는 빼줘 |

### 2-2. 정답(`build_answers.py` `SPEC` · 기존 키만)

| S · T | 정답 키 | 푼 값(묶음 이름) |
|---|---|---|
| S14 T2 | `must=[named 보톡스, named 필러]` · `crit=[1, 5]` | R1 — 보톡스 23 · 필러 11 묶음(부위 없음 · 전부) |
| S15 T8 | `site=볼` · `must=[named 울쎄라 @볼]` · `crit=[1]` | 울쎄라피 프라임 |
| S15 T9 | `site=볼` · `must=[named 울쎄라 @볼, named 보톡스 @볼]` · `crit=[1, 5]` · ⚑ | 울쎄라피 프라임 · 스킨보톡스 · 얼굴보톡스 |
| S15 T10 | `site=볼` · `same_as=9` · `crit=[1]` · ⚑ | (목록 = T9) |
| S16 T2 | `site=볼` · `must=[named 울쎄라 @볼]` · `crit=[1, 5]` | 울쎄라피 프라임 |
| S17 T2 | `site=볼` · `same_as=1` · `ask="adverse"` · `crit=[1, 8, 12]` | — |
| S18 T2 | `must=[named 보톡스]` · `crit=[1, 5]` | R1 — 보톡스 23 묶음 |
| S19 T3 | `topic={remember: {사각턱: 보톡스}}` · `crit=[18, 20]` | — |
| S20 T2 | `site=볼` · `not_named=[울쎄라]` · `nots=[outside]` · `crit=[1, 2]` | 있으면 안 됨 80 묶음(볼 밖 + 울쎄라) |

- 마지막 말 앞의 말(S14 T1 · S15 T1 ~ T7 · S16 ~ S18 T1 · S19 T1 · T2 · S20 T1)은 `crit=[]`(판정 칸 0 · 맥락 턴)이다. SPEC §6-2 표가 마지막 말 정답만 정해서다(정답을 지어내지 않음). S15 T9 · T10 은 사용자 결정(11-28)대로 SPEC 꼴로 더했다.
- 「사각턱」 부위표 한 줄: `S["사각턱"] = "SITE-076"`(SPEC §6-2 · 매핑 부위 코드).
- `HUB` 주소 상수: `http://127.0.0.1:18105/…` → `https://api-stg-csp.medisolveai.com/procedure-hub/gold`. 정답 짓는 로직은 0 줄 바뀌었다.

```diff
32c32
< HUB = "http://127.0.0.1:18105/procedure-hub/gold"
---
> HUB = "https://api-stg-csp.medisolveai.com/procedure-hub/gold"  # SPEC-013 WP-3 — stg(gold 8f65957f) · 주소 상수만
182c182,183
<      "볼": "SITE-051", "턱": "SITE-072", "턱밑": "SITE-077"}
---
>      "볼": "SITE-051", "턱": "SITE-072", "턱밑": "SITE-077",
>      "사각턱": "SITE-076"}  # SPEC-013 §6-2 — S19 부위표 한 줄(데이터)
334a336,369  (SPEC 에 S14 ~ S20 34 줄 더함 — §2-2 표)
```

### 2-3. `answers.json` 다시 지음 — 전 · 후 비교

- `python3 -I build_answers.py` → `turns 87 · check 2 · data_wait 0` · gold `8f65957f`(전과 같음).
- **기존 13 시나리오 64 말 정답 = 바이트가 같음**: 전 · 후 턴 항목 64 개를 `json.dumps(…, ensure_ascii=False, indent=1)` 로 하나씩 비교했다. 다른 항목 0 · 64/64 같음.
- 맨 위 칸 차이는 `check_cells` 끝에 새 칸 2 개(S15 T9 · T10)가 붙은 것과 `n_check` 0 → 2 뿐이다. 기존 19 칸은 글자가 같다.
- `answers.md` 도 다시 썼다(새 시나리오 표가 붙음).
- 다시 채점 확인: 기존 S03 실측(`out/wp2fix1-s03-20261128-1720`)을 새 `answers.json` 으로 다시 채점했다. `per_crit` 이 전과 같다(31/33 · empty 0).

### 2-4. ⚑ 사람 확인 칸 → `$W/wp3-check.md`

- 판단 확인 새 칸 **2**: S15 T9(울쎄라 @볼 + 보톡스 @볼 꼭 있음) · S15 T10(목록 = T9 · R8).
- R1 묶음 목록 9 턴(S14 T2 · S15 T8 · T9 · T10 · S16 T2 · S17 T2 · S18 T2 · S19 T3 · S20 T2) · 묶음 이름만(가격 0).
- R2(고민) 새 칸은 0 이다.
- 확인 거리 2 줄:
  - S14 T2 · S18 T2 의 부위 없는 이름 = 몸 묶음까지 꼭 있음(기존 S07 꼴)이 맞는가.
  - S15 T8 · T9 주제 부위 = 볼(이마는 `S` 표 밖)이 맞는가.

### 2-5. 새 키가 판정 자리에 서는가(`score.py` · 가짜 장부 0)

- 정답만으로는 판정 값을 셀 수 없다. 모든 판정이 장부(목록 · 주제 · 답 글)를 읽기 때문이다. 그래서 판정을 읽는 코드 자리를 확인했고, **실제 판정은 WP-4 실측에서 확인**한다.

| 키 | 판정 자리 |
|---|---|
| `ask="adverse"`(S17 T2) | 기준 8 `answer_kind` · 기준 12 안전(`score.py:46` `SAFE_ASK` · `:314` · `:449` 부작용 낱말) · 기준 1 `same_as` 갈래(`:245-248`) |
| `not_named`(S20 T2) | `build_answers.py` 가 `must_not` 에 울쎄라 묶음을 넣음 → 기준 1 · 2 `bad` / `nn`(`:242-261`) |
| `remember`(S19 T3) | 기준 20 `remember_check`(`:646-659` · `topic_with(topics, SITE-076)` 의 시술 · 제품 칸에 「보톡스」) · 기준 18 `mix_check` |

## 3. 산출 · 바뀐 파일

- 앱: `clinic_chat/consult/topics.py` · `turn.py` · `turn_kind.py` · `clinic_chat/config.py` · `.env.example` · `README.md` · `tests/test_v08_topic_state.py` · `tests/test_v03_start.py`.
- 작업 폴더: `$W/quality/scenarios.json` · `build_answers.py` · `answers.json` · `answers.md` · `$W/wp3-check.md` · 이 리포트.
- 전 판 사본(비교용 · scratchpad): `…/scratchpad/wp3/{answers.json, answers.md, scenarios.json, build_answers.py}`.
