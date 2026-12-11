# [planner] B — 예약 상세 모달: 예약 정보 2열 · 예약메모 칸 · 직원 메모 · 특이사항 표시 (SPEC → 같은 PR #990 → Delivery Issue B → 승인 자동 · 머지 X)

같은 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-memo-fix1-spec` · 같은 브랜치 · 같은 draft PR #990 에 커밋을 얹는다(PR 제목 · 본문에 B 를 더함). A(방 배정 되돌림)와 Delivery 는 **따로**(B 용 새 Issue).

## 읽을 것

- 결정표 `_RESUME.md` §2(2026-12-10 「예약 모달」 · 「KOS 특이사항」 행) — 아래 「사용자 결정」이 최신
- 조사 `research-1-report.md` ② §2-8 ~ §2-12(직원 메모 API · 부품 · JS 범위 · id 충돌 · 다시 그리기 · 권한)
- **승인 시안(정본)**: `design/review.html` · `design/M*-after.html` · `design/shots/*-after.png` · 리포트 `design-1-report.md` · `design-2-report.md` · 아티팩트 https://claude.ai/artifact/XcQqZM55WLiUMYscwnCAc6 (v2)
- 코드(읽기만 · 다른 워커가 A 수정 중 → `git -C /Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1 show 7d00fdd5:<경로>`)

## 사용자 결정(12-10 · 다시 열지 마라)

- 시안 v2 **승인**.
- 예약 정보 2열: 담당자 · 예약 일시 / 지정원장 · 유입 경로 / 귀가희망시각 · 통역 / 희망시술 · **동행 = 맨 아래 전체 폭 한 줄** → 예약메모(칸 80 → 152px · 6줄 · 넘으면 칸 안 스크롤).
- **직원 메모 블록 = 건강정보(· 특이사항) 아래 · 예약 정보 위** 따로 칸. 고객 차트 직원 메모와 같은 동작(목록 중요 먼저 → 최신 · 「중요 수 또는 3개」 + [더 보기] · [메모 추가] · 별표 · ⋮ 수정/삭제 · 작성자/수정자 · 날짜 · 본문 1 ~ 100자). 고객 단위 · DAY 만 저장(KOS 안 감) · 기존 API(`/customers/{id}/chart/memos…`) 재사용 · 새 DB 없음.
- **특이사항 = (가)**: 지금처럼 건강정보 아래 「특이사항」 줄(KOS 고객 메모 · 읽기만) 그대로 · 직원 메모 블록에 「기존 고객 메모」 안 넣음.
- 메모 부품 = **고객 차트와 공용**으로(템플릿 맥락 · 응답 조각 · 토스트 대상 · JS 범위 `[data-cc-chart]` 일반화 · CSS 범위 `.cc-dialog` — 조사 §2-12 · 시안 리포트 「구현 때 같은 범위 문제」). 고객 차트 동작은 바뀌면 안 됨(회귀 시험).
- 웹만(앱 제외) · 권한 = 지금 API 그대로(활성 직원 쓰기 · 수정/삭제 작성자나 관리자) · KOS 반영 대기 중에도 메모 가능.
- **KOS 특이사항이 DAY 에 안 뜨는 버그 = B 범위**(사용자 「띄우는 것까지 우리 일」). 원인은 fix 워커 조사 중(`fix-1-report.md` — 아직 없음). **SPEC 에는 「KOS 고객 메모(특이사항)가 DAY 고객 `customer_notes` 로 동기화되어 모달에 보인다」 규칙 · 완료 조건만 두고, 원인 · 고칠 곳은 코디가 조사 결과를 주면 추가 지시로 넣는다.** 그 전까지 Delivery 발행은 하지 말고 SPEC 커밋 · push 까지만 하고 보고.

## 할 것

1. SPEC-007(예약 상세) 다음 고침 번호로 위 결정 반영 — 화면 배치 · 직원 메모 블록 동작 · 상태별(예약 · 접수 · … · 귀가 완료 모두 같은 블록) · 오류(낙관 잠금 409 · 토스트 = 예약 모달 안) · 다시 그리기(SSE · 쓰기)에 편집 중 칸 보존 여부는 **조사에서 확인 안 됨 → OQ** · 고객 차트가 겹쳐 열릴 때 id 충돌 → 공용 부품 조건으로.
2. 직원 메모를 정의한 SPEC 이 없다(조사 §2-12 9) — `customer_memo` 데이터 · API 를 SPEC-000(데이터) 또는 알맞은 SPEC 에 **지금 코드 그대로** 적는다(새 정책 금지).
3. 문구 = 지금 모달 · 고객 차트에 있는 것만(시안과 같음). 짓지 마라.
4. lint `products/day/` ERROR 0 → 커밋 · push(#990). **Delivery 는 아직**.

보고: `planner-b-1-report.md`(고친 절 표 · sha · OQ) 뒤
`orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] planner B-1 완료 — <sha>" --enter`
