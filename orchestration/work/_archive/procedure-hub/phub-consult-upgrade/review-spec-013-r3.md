# SPEC-013 재검수 2 — 0.1.2 (reviewer_doc · 2026-11-28)

> **판정 PASS** — P0 0 · P1 0 · P2 1.
> 재검수 1 의 새 P1 3(A · B · C)은 모두 닫혔다. P2 6 은 고침 4(1 · 3 · 4 · 5)와 넘김 2(2 · 6 → §6-1 기록 칸)이고, 둘 다 맞다.
> 이번 고침은 결정에 맞다. `changed` · `new_nodes` · `unmatched` 는 모두 1차 출력 칸과 기록 칸의 비교뿐이고, 새 칸 · 새 규칙 · 뜻 판단은 0 이다.
> P2 1 건: §3-5 의 `kos_block.py` 줄 범위가 한 줄씩 어긋난다. 실제 `excluded` 는 272-273, `blocked` 는 274-275, `ask_topic` 은 269-271 이다. 이름은 맞으니 코드 워커가 이름으로 찾으면 된다.
> 앞 회차에 닫힌 절은 다시 열지 않았다. 실물 0 · 수정 0 · 커밋 0.

근거: SPEC 0.1.2(부록 A 「재검수 r2」 줄 501 ~) · `review-spec-013-r2.md` · 앱 `/Users/kknaks/git/clinic_chat` `a21c888` · 측정 판 `_archive/procedure-hub/phub-consult-demo/quality/`.

---

## 1. 새 P1 3

| 지적 | 고친 곳(SPEC 줄) | 다시 확인 | 판정 |
|---|---|---|---|
| P1-A R12 통째 지움 → `excluded` 지시 사라짐 | §3-5 R12 줄(344) · 줄 셈(350) | R12 는 이제 「고침」 이다. `topic_move` · `ask_topic` 두 구절만 지우고 `excluded` 문장은 남긴다. `grep -no excluded prompts/consult.json` → 392 한 줄(3차가 읽는 유일한 줄 · SPEC 근거와 같음). 셈 = R 지움 3(R8 · R18 · R19) + 고침 2(R12 · R13) + 블록 지움 5 + 고침 2 + 그대로 2(150 · 402) = 14 · 요약 4 · §1 ⑦(56) · grep 14 줄과 맞음 | 닫힘 |
| P1-B 객체 diff 소비처 | §3-3 `turn.py` 줄(282-284) | `:506` → `:514`: `changed` = `understand.changed[]` 가 비지 않음. D11 말만 턴이면 늘 거짓이라 지금 talk `terminal` 과 같다. `:1211-1213`: `new_nodes` = `changed[]` 에서 지금 주제에 새로 든 값 · `new_guess` 지움 → `blanks._rank`(`blanks.py:80-83`) 순위 항 하나가 빠진다(급 없음과 맞음). `:1248` 은 `_viewing` 과 같이 지움. `grep -n 'self\.changed\|new_nodes\|new_guess'` 자리(turn 370 · 506 · 514 · 1211-1213 · 1224 · blanks 80-83 · 93 · 110-111)를 모두 덮는다 | 닫힘 |
| P1-C after6 다시 채점 불가 | WP-2 끝 조건(450) | 「새 코드로 S03 1 회 → `score.py` 판정 na 0 · 오류 0」. S03 정답(`build_answers.py:211-225`)에는 split · `topic_must` · `remember` · `topic_not` · `not_named` 가 있고, 기준 1 · 5 · 6 · 7 · 17 · 18 · 19 · 20 · 22 가 선다. 장부 꼴(`topics[].sites` · `conditions` · `items` · `active_topic`)을 읽는 판정이 거의 다 걸린다. 1 회 실행이어도 기준 6 은 판정이 선다(`score.py:754-755` — 실행 하나면 같음 = pass, na 아님). S03 은 확인 필요 0 · 빈 정답 0(after6 기준)이라 데이터 쪽 na 도 없다. 그래서 끝 조건을 실제로 할 수 있다 | 닫힘 |

## 2. P2 6

| 지적 | 처분(SPEC 줄) | 확인 | 판정 |
|---|---|---|---|
| P2-1 13 → 14 줄 | §1 ⑦(56) | 「14 줄 처분」 | 맞음 |
| P2-2 S16 이 지금 코드로도 통과 | §6-1 기록(416) 넘김 | 기준선 결과로 「새 꼴 아님」 을 적는다. 0 꼴은 S15 기록이 본다 | 넘김 맞음 |
| P2-3 `unmatched` | §3-4(320) | `fetch.about` ≠ `"topic"` 을 더했다. 1차 출력 칸이라 데이터 규칙이다 | 맞음 |
| P2-4 `kos_block` `changed` | §3-5 끝(350) | `:253-255` 지움. 3차 프롬프트에서 `changed` 를 읽는 줄은 0 이다(grep 0 · 다시 확인) | 맞음 |
| P2-5 `shown` 문장 | §3-3(273 · 293 · 294) | `shown.synergy` 만 대화 기록으로 옮긴다(`synergy.py:115` · `:153` · diff `:132`). `shown.lists`(`turn.py:1403-1406`) · `shown.info`(`:1427`)는 지운다. `turn.py:1214` `list_shown` 은 `list_state` 를 보지 `shown` 은 안 본다 → 영향 0 | 맞음 |
| P2-6 기준 18 채점 꼴 | §6-1 기록(416) 넘김 | 실측 리포트에 적는다 · 채점 고침 아님 | 넘김 맞음 |

## 3. 이번 고침이 낸 모순 · 결정 어김

- 결정 어김: 0.
  - `changed` · `new_nodes` 는 기록 칸 `understand.changed[]` 를 읽을 뿐이다.
  - `unmatched` 는 1차 칸(`subjects` · `kinds` · `out` · `fetch.about`)을 비교할 뿐이다.
  - 셋 다 낱말 · 부호 · 말 꼴을 안 본다.
- 이름 겹침: 지우는 `kos_block` 표지 `changed`(P2-4)와 남는 턴 지역 값 `changed`(P1-B)가 이름이 같다. 서로 다른 것이고 앞 것은 지워지므로 충돌은 없다(지적 아님).

### P2-1(새) — §3-5 `kos_block.py` 줄 범위가 한 줄씩 어긋남

- SPEC:350 은 「`kos_block.py:259-268`(… `ask_topic`) · `:273-274`(`blocked`) 를 지우고 `excluded` 는 남긴다」 이다.
- 실제 줄(`a21c888`)은 다음과 같다:
  - `ask_topic`: 269-271
  - `excluded`: 272-273(남김)
  - `blocked`: 274-275
- 줄 번호대로 지우면 `:273` `out["excluded"] = …` 가 함께 지워지고 `:269-271` `ask_topic` 은 남는다. 표지 이름은 맞게 적혀 있으므로 동작 위험은 낮다.
- **고칠 꼴**: 「`:259-271` · `:274-275`」 로 줄 범위만 바로잡는다(또는 WP-2 브리프에 「표지 이름으로 찾음」 한 줄).

## 4. 검증 기록

| 무엇 | 명령 | 결과 |
|---|---|---|
| `excluded` 프롬프트 줄 | `grep -no excluded prompts/consult.json` | 392 하나 |
| `kos_block` 표지 줄 | `sed -n 252-276p kos_block.py` | changed 253-255 · ask_topic 269-271 · excluded 272-273 · blocked 274-275 |
| `shown` 쓰는 곳 | `grep -n shown turn.py` | 1214(`list_shown` — `list_state`) · 1403 · 1406 · 1427 |
| S03 정답 · 기준 | `sed -n 210-225p build_answers.py` · `score.py:740-755` · `:360-370` | 기준 1 · 5 · 6 · 7 · 17 · 18 · 19 · 20 · 22 · 실행 1 회 기준 6 판정 섬 |
| 실물 호출 | — | 0 |
