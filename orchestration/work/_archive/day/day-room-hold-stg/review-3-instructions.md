# [reviewer] 3차 — [종료] 조작에서 바로 「방 배정」(개정 ㊱ 고침 1) 코드 검수

같은 워크트리 · 읽기만 · 리포트 1개(같은 폴더 `review-3-report.md`) · 전체 check.sh · 로컬 스택 금지.

- 스펙 정본: `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-hold-stg-spec/products/day/20-spec/spec-002-procedure-board.md` 개정 ㊱ **고침 1**(:58) · 규칙 12 · 41 ⑦ ⓐ/ⓑ · 케이스 표 [종료] 5행 · X29 · X35 · X38 ~ X40 · `spec-000` §2.2.1 원칙 5줄
- 결정: 같은 폴더 `_RESUME.md` §2 2026-12-06 행들(사용자: 「쓰기 원칙 위반」 · 「20초 동안 kos/day 조작 들어가면 꼬임」 · 「원칙으로」)
- backend 보고: 같은 폴더 `be-6-report.md` · 지시 `be-6-instructions.md` · 대상 = `git diff`(미커밋 11파일) 위 커밋 `b7a6fb1f`

**특히 볼 것(틈 · 엇갈림)**
1. 원칙 위반이 남았나: ⓐ 가 누른 직원 토큰 · 같은 event · 같은 순서 키 · [종료] 응답이 확인까지 · 4xx 전체 실패 · 재전송 없음.
2. **틈**: [종료] 완료 2xx 와 만들기 보내기 사이 · 만들기와 방 넣기 사이에 KOS [귀가 대기] · 방 이동 · 시술 추가 · DAY [귀가 대기] · 방 옮기기가 끼면 각각 결과(보내기 직전 상세 읽기 뒤 실제 보내기 사이의 틈 포함). 귀가 대기 방에 「방 배정」이 열린 채 남는 길이 있나.
3. ⓑ 판정 = 지금 상태 하나 · 출처 무관 실패 거름 · soft delete 한 큐 행이 `wait` · 반영 대기 판정 · 「만드는 중」(`room_assign_creating` · 409 `room_held`) · 마무리(unknown) 길과 어긋나지 않나.
4. 상세를 못 읽으면 그대로 보냄(EmrError) — 근거 있나.
5. 조용히 통과하는 자리 · 기존 시험 기대값(화면 글자 포함 grep) · mypy 전체.

판정 PASS / WARN / FAIL · 지적마다 파일:줄 + 근거 + 고칠 방향 · e2e 에서 볼 틈 시나리오 목록. 완료 보고는 preamble 의 worker_done 방식(두 명령 · 코디handle `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`).
