# [planner · 고침 1] SPEC 검수 1 WARN W1 ~ W12 + OQ 기본값 닫기

같은 터미널이면 앞 맥락 그대로. 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec`(미커밋 변경 그대로 이어서 · **커밋 · push 하지 마라**). 새 터미널이면 `day-reservations-fix2-spec-brief.md` 부터 읽어라(같은 폴더).

## 읽을 것

- 검수: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/review-doc-1-report.md`(W1 ~ W14 · §2-5 OQ 분류)
- 결정 표 새 행: 같은 폴더 `_RESUME.md` §2 「2026-11-30 검수 1 코디 기본값」 행

## 할 것

1. **W1** 쓰기 큐 예외(007 Rule 1 · 002 §3 「재전송 · 실패」 · Rule 13 · ⑧ ①에 같은 말로):
   - 같은 묶음 안 동시 op = **오더 메모 · 방 배정 추가** 둘만.
   - **오더 메모 실패는 뒤 op(작업 · 방 · 단계)을 막지 않는다** — 메모 op 만 `failed` · 실패 토스트 [다시 시도].
   - **방 배정 추가 실패는 막는다**(지금 규칙 그대로 — 뒤 op `failed`).
2. **W2** ⑧ ③ · 002 ㉝ ① · 규칙 41 머리에: 자동 완료 = `PROCEDURE_WAITING` 2xx **∧ 방 배정 추가 2xx(sequence 읽은 뒤)** · 체인 op 은 **[시술 대기] 요청 때 함께 쌓음**(규칙 41 ③ 「반영 대기 있으면 건너뜀」에 걸리게) · 대상 판정 = 그 체인이 지정한 방 · op 출처 `room_assign.auto_complete`.
3. **W3** 케이스 한 줄 + ⑧: 작업 생김 · 단계 실패 → 모양 = 접수로 되돌림 · 목록 = 스냅샷(Rule 14) · **[다시 시도] = 실패한 op 부터 남은 op 만**(작업 다시 추가 안 함 · D22 뜻) · 그 상태에서 [시술 대기]를 다시 누르면 이미 있는 작업은 다시 만들지 않음.
4. **W4 ~ W9** 옛말 고치기(검수 「고칠 방향」 그대로). W9 = 008 :312 · :444 · :445 · :960 「한 시간」 → 「그 줄 `[startMin, 다음 줄 startMin)`」.
5. **W10** 007 고침 10 끝에 한 줄: 「ext 상세(health · 이전 방문 · 신분 · 회차) · /agency 폼 국가번호 목록 = 이번 범위 밖(지금 그대로)」.
6. **W11** `round.used` = 작업 있는 방문 · 살아 있는 작업 행에서 **null · 화면은 `current`**.
7. **W12 · OQ-D63 동작** = 보내는 중(확인 전) **다음 단계 버튼은 꺼짐**(D52 잠금 뜻 그대로 · 화면 모양만 먼저 넘김). OQ-D63 은 「보내는 중」 글자만 남긴다.
8. **OQ 닫기(기본값 · 결정 표 행 인용)**:
   - OQ-R49 = 옮기기 미리보기도 같은 5장 규칙(같은 함수)
   - OQ-D55 = 노쇼 뺌 · 귀가 넣음(planner 해석 확정)
   - OQ-D56 = 실패 outbox 「정리」 = **화면 새 경로 없음** · ③ ② 겹침 막기로 재발 방지 · 이미 남은 실패 행은 코디가 dev 에서 손으로 닫음(SPEC 은 「운영 정리 = 코디 몫」 한 줄)
   - OQ-D58 = 미리 채움 없음 · 목록 밖 값 = 「선택 안 됨」(번호 있으면 필수라 보낼 수 없음)
   - OQ-D59 = 메신저 아이디 칸 = **질문 제목 「사용 중인 메신저」의 「없음」 아닌 선택지 전부**(6 「질문 제목으로 가름」과 같은 기준 · `isSubText` 안 봄 · be-probe 5-R2 저장 O)
   - OQ-D60 = 「없음」 누르면 같은 질문 다른 답 풀림 · 다른 답 누르면 「없음」 풀림(사용자 11-30 설명 그대로)
   - OQ-D62 = 고객 차트 신분 뱃지도 같은 판정(고객 단위)
   - OQ-D67 = outline `ss`(28 · 지금 높이)
   - OQ-D69 셈 = 취소 작업 행 회차 = `current − 1`(planner 해석 확정) · 색은 남김
   - OQ-D70 = 같은 글자 토스트가 다시 오면 기존 한 장을 맨 앞으로 · 시간 다시 셈
   - OQ-121 = DAY 쓰기 확인 **그리고** 동기화가 본 KOS 쪽 귀가 · 작업 취소(KOS 화면에서 한 것) 둘 다 시술권 다시 읽기
9. **남길 OQ = 화면 글자 · 모양만**(D57 · D61 · D63 글자 · D65 · D66 · D68 모양 · D69 색) + 확인 안 됨(D50 · D54 · D64). 「글자 없으면 비움 · 지금 글자 유지」로 구현 착수를 막지 않는다고 표시.
10. log.md PR 칸은 그대로(코디 몫). `python3 scripts/lint-pipeline.py --strict` products/day ERROR 0.

## 금지

결정 다시 열기 · 화면 문구 짓기 · 공개(open) KOS 경로 · 커밋 · push · WORK · Delivery · 12(여권 국적).

## 보고

`/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/planner-fix-1-report.md` — W 별 고친 줄 · 닫은 OQ · 남은 OQ · lint. 완료 보고 두 명령(subject 「planner 완료: 고침 1」 · 이번 dispatch 의 task-id · dispatch-id · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448` — preamble 이 다르면 preamble).
