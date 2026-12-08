# planner 2차 — SPEC-010 검수 WARN 10 반영

워크트리 그대로(`/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec`). 커밋 · push 금지.

1. 읽기: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/review-doc-1-report.md`(W1 ~ W10) · 같은 폴더 `_RESUME.md` §2 맨 위 새 두 행(12-07 · 배정 목록 거름 범위 · W2 ~ W10 처분).
2. 고칠 것:
   - W1: 이제 §2 에 결정 행이 있다 — 「(결정 …)」 근거 표기를 그 행으로 맞추기만(OQ 로 내리지 않는다).
   - W3: create 2xx 뒤 reorder 실패 = `unknown` → 마무리(선례 `outbox_delivery.py:469-482`) · 확인 함수가 새 KOS id 를 잇고 DAY 칸을 쓴다 · `failed` 로 다시 누르게 하지 않는다. 만들기 자체 5xx · 시간 초과(응답 id 없음) 한 줄도. OQ-RS-5 기본값 · 010:234 케이스 행 같이.
   - W4: 같은 구역(`zone:{zone_id}` · `zones:{hospital_id}`)에 반영 대기 KOS 쓰기가 있으면 그 구역의 DAY 전용 쓰기(D1 ~ D3)도 409 `conflict`(기존 글자).
   - W5: 결과 = 기존 설정 결과 모달(`staff_settings_write_result`) 본문 글자 그대로 · 모달 제목 = 새 OQ(기본값 페이지 제목 「시술실 관리」) · 010:236 도 설정 갈래 글자로.
   - W2 · W6 · W7 · W8 · W9 · W10: 리포트의 「고칠 문장」대로.
3. 고친 뒤 W1 ~ W10 마다 「고친 자리(파일:줄)」 표 + `python3 scripts/lint-pipeline.py --strict` → products/day ERROR 0.
4. 완료 보고는 처음 브리프 §9 두 명령 그대로(subject 「planner 2차 완료: SPEC-010 WARN 반영」).
