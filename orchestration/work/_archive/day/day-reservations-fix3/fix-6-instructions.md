# 고침 6 — [예약 변경]에서 유입 경로 · 예약 메모 고치기 (사용자 12-08 dev E2E · 바로)

- 브랜치: 코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix3` 는 지금 `kknaksss/day-reservations-fix3-ci`(dev `3be71269` + 고정본 1커밋 · PR #346). **이 브랜치 위에서** 작업(코디가 같은 PR 에 얹음). 커밋 · push 금지.
- 결정: [예약 변경] 창에서 **유입 경로(셀렉트 · 등록 창과 같은 목록)** · **예약 메모(텍스트 에어리어)** 를 고칠 수 있다. 지금 「보기만」(`span.day-res-bk__ro`)을 등록 창과 같은 칸으로. 옮기기(끌어 놓기) = 키 없음 = 그대로. 빈 값 = 비움(메모) · 유입 「선택」 = 안 바꿈.
- KOS: `update-reservation` 의 `reservationMemo`(이미 `GUARDED_MEMOS` 에 있음) · `funnel`(등록 reserve 와 같은 꼴 — category FUNNEL 핫픽스 규칙 그대로) — 안 바꾼 칸은 키 없음. **KOS DEMO 실물 1회**(앞과 같은 조건 · 시험 고객 · 원래 값 복구 · local 로그인 해제): 메모 바꿈 · 유입 바꿈 · 키 없음 = 유지.
- backend = 서비스 · KOS 쓰기 · 시험 / frontend = 창 칸 · 라우터 form 이름(backend 와 맞춤 — `funnel_id` · `memo` 등 등록 창 form 이름 그대로) · 화면 시험 · verify-day-web 한 줄.
- 검증: 바꾼 시험만 1회 + `./scripts/check.sh --static`(taut 포함) 통과. 터미널 주입으로 짧게 보고.
