# SPEC-013 재검수 1 — 0.1.1 (reviewer_doc · 2026-11-28)

> **판정 FAIL** — P0 0 · **P1 3**(새로 생김) · P2 6.
> **앞 지적 닫힘 17 / 17**: P1 9 모두 닫혔다. P2 는 4 를 고쳤고 4 는 기록 칸으로 넘겼다(받아들임).
> 새로 생긴 것은 결정에 맞다. 「주제 보기」 는 저장 · 급 · 장부가 없어서 객체를 되살린 것이 아니다. D11 은 1차 출력 칸만 비교하는 데이터 규칙이다. `zero` · `changed[]` · `dropped_topics[]` 는 기록 칸이다.
> P1 은 고치며 생긴 것 셋이다. ① 3차 R12 를 통째로 지워 남는 표지 `excluded` 의 지시가 사라진다. ② 객체 diff 를 읽던 `turn.py:506` · `:514` · `:1211-1213` 의 처분이 없다. ③ WP-2 끝 조건 「after6 한 판 다시 채점」 은 원본이 없어서 할 수 없다.
> grep 재현: 객체 142 줄 · 14 파일(파일별 수까지 같음) · 3차 프롬프트 14 줄(pick 333 뺌) · 치환 자리 `verify.py:25-27` · `fetch_read.py:43` · `:54` — 모두 SPEC 과 같다.

근거: SPEC 0.1.1(이하 「SPEC」 · 490 줄) · 앞 검수 `review-spec-013.md` · 앱 `/Users/kknaks/git/clinic_chat` `a21c888` · 측정 판 `_archive/procedure-hub/phub-consult-demo/quality/`. 실물 호출 0 · 수정 0 · 커밋 0.

---

## 1. 앞 지적 → 0.1.1(부록 A 줄마다 절을 열어 확인)

| 지적 | 고친 곳(SPEC 줄) | 확인 | 판정 |
|---|---|---|---|
| P1-1 셈 문장 | 새 4(140) · §1 ④(47) · §1-2(92-93) | 「시술 · 제품 칸은 합쳐 한 고르기 · 품으면 좁은 쪽 · 뺌」 — `detect.py:326` · `:353-373` 과 같다 | 닫힘 |
| P1-2 옮긴 문장 속 지운 칸 · `about` 겹침 | §2-3(155-167) · 새 2(138) | 맨 위 칸 `subjects` · `fetch.about` 값 `"subjects"` · 「kind = new」 지움 · 20-5 「sites」 → 「지금 주제의 site」 · 「규칙 11」 → 「새 10」. `FETCH_ENUMS` · `FETCH_DEFAULT`(`verify.py:25-27`) · `fetch_read.Plan`(`fetch_read.py:43` · `:54`) 줄 번호를 확인했고 맞다 | 닫힘 |
| P1-3 1차 칸 소비처 · talk | §3-4(303-321) · D11(359) | 앞 검수 §2-3 의 8 자리 + `sites`(`:488` · `:507`) · `withdraw` · `pairs`/`topic` 까지 11 자리. `unmatched` · `qy7_new` 를 데이터로 지음 | 닫힘(단 `unmatched` 정의 P2-3) |
| P1-4 grep 범위 · 파생 칸 · BK5 · 표 밖 줄 | §3-3(245-301) | grep 다시 돌림: **142 줄 · 14 파일**, 파일별 수(turn 38 · blanks 31 · plan 24 · listing 11 · synergy 7 · material 6 · verify 5 · sites 5 · understand 4 · turn_kind 4 · site_filter · close · carry 2 · e8 1)가 같다. `procedures` · `concern_sites` 는 주제 보기에 턴 지역으로 붙는다. BK5 는 지운다. `:497` · `:1288` · `:1424` 도 처분했다 | 닫힘(단 diff 소비처 — **P1-B**) |
| P1-5 3차 프롬프트 | §3-5(323-341) | grep 다시 돌림: pick 줄 333 을 빼면 **14 줄**(75 · 76 · 87 · 150 · 158 · 159 · 246 · 257 · 388 · 392 · 393 · 398 · 399 · 402). 처분 셈 R 지움 4 · 고침 1 · 블록 지움 5 · 고침 2 · 그대로 2 = 14 가 맞다. R13 새 문장은 결정 3 과 맞다 | 닫힘(단 R12 — **P1-A**) |
| P1-6 D4 · D7 | D4(352) · D7(355) · §1-1(63-64) | 보인 주제만 갱신 · 안 내면 지움 · 한도 밖 그대로 · `n1` → 새 id · 값별 셈(`고르기 = {v}`) · held 때 `items` = 앞 턴 `items` · `(n)` = 「(0 · 앞 목록 k 보임)」 | 닫힘 |
| P1-7 장부 꼴 | §6-1(405) | `topics[]` 꼴 유지 · `score.py` 0 줄 · `KEEP_CONSULT` 에 `zero` · 없어지는 칸 None 허용. `score.py` 가 읽는 줄(`:217` · `:232` · `:265` · `:389` · `:600-609` · `:653-655`)을 확인했다 | 닫힘(단 끝 조건 — **P1-C**) |
| P1-8 정답 키 · S16 순환 | §6-2(411-424) | 기존 키만 쓴다. `not_named`(`build_answers.py:224` · `:418-420` → `must_not`) · `ask` · `remember` · `same_as` · `check` 를 확인했다. `PROC_WORD` 보톡스 · 필러(`:35`)가 있어 S14 · S18 `named` 가 풀린다. `score.py` 기준 1(`:244-250`) · 2(`:251-260`) · 18(`mix_check` `:615`) · 20(`remember_check` `:645`) 이 이 키로 선다 | 닫힘(단 S16 새 꼴 P2-2) |
| P1-9 가름 · 끝나는 꼴 | §6-3(426-431) | after6 §4 답 글 쪽 방식(1차 출력 대조 안 씀) · 같은 코드 탓 줄이 두 회차 이어 남으면 멈추고 사용자에게 | 닫힘 |
| P2-1 「말 꼴 0」 범위 | 요약 4 · §2-2(152) | 「상태 쪽 0 · kinds/fetch 예시는 SPEC-011」 | 닫힘 |
| P2-2 S15 기준 10 · T9 · T10 | §6-2 S15 기록 · §8 · §9-2 | 기록 열 · 시나리오 문장 확인에 묶음 | 넘김(받아들임) |
| P2-3 이름 일치 값 | WP-1 기록(439) | 턴 수 기록 | 넘김(받아들임) |
| P2-4 안 바뀐 주제 흔들림 | §6-1 기록(407) · WP-2 | `understand.changed[]` 기록 칸 | 넘김(받아들임) |
| P2-5 `current:"n1"` | §1-2(90) · D4 ④ | — | 닫힘 |
| P2-6 T8 재생 통과 꼴 | WP-2(440) | S15 T8 정답과 같음 | 닫힘 |
| P2-7 허브 호출 수 | §6-1(407) | 턴당 허브 호출 전 → 후 | 넘김(받아들임) |
| P2-8 소계 · S15 출처 | §3-3(301) · §6-2 S15(416) | 파일 단위 합 142 · 장부 L311 ~ L329 · T3 = L315 | 닫힘 |

---

## 2. 새로 생긴 것이 결정에 맞나

| 새것 | 판정 | 근거 |
|---|---|---|
| 「주제 보기」(SPEC:255-267) | ✓ 객체를 되살린 것이 아님 | 매 턴 주제 칸에서 짓는다. 저장 0 · 장부 0 · 급 없음(`axis_items` = 칸 값 전부 · SPEC:265). `focus` = 지금 주제 `concern` 첫 값이다. 판단 없이 칸을 그대로 옮긴다. 누적 객체(`state.update` · `confirmed` 승격)와 달리 앞 턴 값을 쌓지 않는다. `asked` · `shown` 은 대화 기록으로 옮긴다(판단 재료 아님) |
| D11 말만 턴(SPEC:359) | ✓ 데이터 규칙 | 1차 출력 칸(`subjects` 빔 · `kinds` 빔 · `out` false)과 「주제 목록 = 앞 턴」 같음 비교뿐이다. 낱말 · 부호 · 말 꼴을 안 본다. 지금 talk 갈래 코드를 다시 쓴다 → 가볍다 |
| `qy7_new` · `unmatched` 새 정의(SPEC:311-312) | ✓ 데이터 | 앞 → 뒤 칸 비교 · 1차 칸 비어 있음. 다만 `unmatched` 의 범위는 P2-3 |
| `zero{topic, values, held}` | ✓ 가벼움 | 7 표지를 한 칸으로 줄인다. 값별 셈은 `detect.items` 를 다시 부를 뿐(새 셈 꼴 없음) |
| `understand.changed[]` · `dropped_topics[]` · `ids_fixed[]` | ✓ 가벼움 | 기록 칸이고 판단에 안 쓴다(SPEC:407 「규칙 아님」). `changed[]` 는 P1-B 의 대체 재료로도 쓸 수 있다 |
| §9 | ✓ | 뜻 갈래 0 |

---

## 3. 0.1.1 이 고치며 새로 낸 빠짐 · 모순

### P1-A — 3차 R12 를 통째로 지우면 `excluded` 지시가 사라진다

- SPEC §3-5(335)는 「392 R12 · `topic_move` return · `ask_topic` → **지움**」 이다.
- 그런데 R12 원문(`prompts/consult.json:392`)의 끝 문장은 「**excluded 가 있으면 뺀 시술 · 제품을 빼고 말한다.**」 다.
- `excluded` 는 남는 표지다. 주제 `exclude` 칸은 그대로이고, `kos_block.py:272-273` `ir["excluded"]` 도 남는다. 3차 프롬프트에서 `excluded` 를 읽는 줄은 이 한 줄뿐이다(`grep -no excluded prompts/consult.json` → 392 하나).
- **고칠 꼴**: R12 를 「지움」 이 아니라 「고침」 으로 바꾼다. `topic_move` · `ask_topic` 두 구절만 지우고 `excluded` 문장은 남긴다. 셈은 R 지움 3 · 고침 2 로 바뀐다.

### P1-B — 객체 diff 를 읽던 곳의 처분이 없다

`self.diff` 는 `cst.update` 가 만든다(`turn.py:502`). SPEC 은 이 줄을 지운다(§3-3 「`:499-503` 지움」). 그런데 이 diff 를 읽는 곳은 객체 grep 에 걸리지 않아서 표에 없다:

| 자리 | 하는 일 |
|---|---|
| `turn.py:506` → `:514` | `self.changed`(add · state · withdraw · focus 가 있었나) → talk 턴 `_after(terminal=not self.changed …)` |
| `turn.py:1211-1213` → `blanks.py:80-83` · `:110-111` | `new_nodes` · `new_guess` → 빈 칸 고르기 순위(`_rank`) |
| `turn.py:1248` | `_viewing` W-2(같은 턴 새 고민이 이김) — SPEC 이 `_viewing` 을 지우므로 같이 사라짐(처분 한 마디면 됨) |

**고칠 꼴**: §3-3 `turn.py` 줄에 데이터로 한 줄씩 적는다.
- `new_nodes` = `understand.changed[]` 에서 이번 턴 지금 주제에 새로 든 값
- `new_guess` 는 지움(급 없음)
- `changed` = `changed[]` 가 비어 있지 않음(D11 말만 턴이면 늘 거짓 — 지금 talk 턴 `terminal` 과 같음)

### P1-C — WP-2 끝 조건 「`score.py` 로 after6 한 판 다시 채점해 0 칸 다름」 은 할 수 없다

- after6 산출 원본(`out/after6-20261124-1236` · 장부)은 로컬에 없다. 리포트:57 이 이미 적었고, 지금 `mdfind -name after6-20261124` · `find … -name 'after6*'` 도 0 건이다.
- 원본이 있어도 그것은 **옛 코드 장부**라서, 새 장부 꼴(§6-1)이 `score.py` 와 맞는지는 알 수 없다.
- **고칠 꼴**: 「새 코드로 기존 시나리오 하나(예: S03 — 찢기 · `remember` · 기준 18 · 20)를 1 회 돌려, `score.py` 가 오류 없이 그 시나리오의 기준 칸을 모두 판정하는가(na · 오류 0)」 로 바꾼다.

---

## 4. P2 — 6(나중)

| # | 고칠 곳 | 고칠 꼴 |
|---:|---|---|
| P2-1 | §1 ⑦(50) | 「3차 프롬프트 13 줄」 → 14 줄(요약 4 · §3-5 · 부록 A 와 맞춤) |
| P2-2 | §6-2 S16(417) | 새 S16(① 고민만 ② 울쎄라도 같이)은 **지금 코드로도 통과**한다. #45 채움 → 울쎄라 × 볼처짐 > 0 이라 리포트 §4 ✗ · △ 칸을 재지 않는다. 0 꼴(보톡스 × 볼처짐)은 S15 기록에만 있다. 기준선(지금 코드 63 턴)에서 S16 이 통과로 나오면 「새 꼴이 아님」 이라고 기록에 적는다 |
| P2-3 | §3-4 `unmatched`(311) | 「`subjects` 빔 · 주제 같음 · `kinds` 있음」 은 지금 주제를 대상으로 한 물음(1차 `fetch.about="topic"` · 예: S07 T3 「그럼 부작용은 ?」)에서도 참이 될 수 있다. 그러면 3차 R22 끝 구절로 「못 찾았다」 쪽에 기운다. 조건에 「`fetch.about` ≠ `"topic"`」(1차 출력 칸 · 데이터)을 더한다 |
| P2-4 | §3-5 `kos_block` | `kos_block.py:253-255` `changed`(이번 턴 칸 `turn_conditions` 에서 지음)는 처분이 없다. `turn_conditions` 가 없어진다. 3차 프롬프트는 이 칸을 안 읽는다(grep 0) → 지움 또는 `understand.changed[]` 로 |
| P2-5 | §3-3(267) | 「`consult.diff` 의 `shown` 줄은 지금도 있다」 는 반만 맞다. `shown.info`(`turn.py:1427`)는 diff 에 없고, `shown.lists` diff 줄(`:1406`)은 code = focus 뿐이다. 읽는 곳은 `shown.synergy`(`synergy.py:115` · `:153` · diff 줄 `:132` 있음)뿐이라 동작 영향은 없다 → 문장을 「synergy 만 대화 기록으로 · lists · info 는 읽는 곳 0 이라 지움」 으로 |
| P2-6 | §6-3 가름 · 기록 | 기준 18 `mix_check`(`score.py:621-624`)는 한 주제에 얼굴 부위가 둘 이상이면 섞임으로 친다. 새 설계에서는 1차가 「볼 · 이마」 를 한 주제로 두는 꼴이 흔해진다. 기준 18 이 「처음 떨어짐 = 코드 탓」 으로 나오면 이 채점 꼴 때문인지 실측 리포트에 적는다(기록 · 채점 고침 아님) |

---

## 5. 검증 기록

| 무엇 | 명령 | 결과 |
|---|---|---|
| 객체 grep | SPEC:250 그대로 | 142 줄 · 14 파일 · 파일별 수 SPEC 과 같음 |
| 3차 프롬프트 grep | SPEC:325 그대로 | 15 줄 중 333(pick) 빼고 14 · SPEC 과 같음 |
| `excluded` 읽는 프롬프트 줄 | `grep -no excluded prompts/consult.json` | 392(R12) 하나 |
| diff 소비처 | `grep -n 'self\.changed\|new_nodes\|new_guess' turn.py blanks.py` | turn.py 506 · 514 · 1211-1213 · 1224 · blanks.py 80-83 · 93 · 110-111 |
| fetch 값 자리 | `sed -n 22,30p verify.py` · `sed -n 40,56p fetch_read.py` | `verify.py:25-27` · `fetch_read.py:43` · `:54` 맞음 |
| 정답 키 | `grep -n not_named build_answers.py` · `PROC_WORD` | `:224` · `:418-420` · `:35` 있음 |
| after6 원본 | `mdfind -name after6-20261124` · `find … -name 'after6*'` | 0 |
| 실물 호출 | — | 0 |
| 확인 안 됨 | — | S16 · S15 기준선 실제 판정(실물 0) |
