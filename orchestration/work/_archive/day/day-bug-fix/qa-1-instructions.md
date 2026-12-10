# [qa] 로컬 스택 headless — Delivery #358 수납 · #359 카드 · 바운스 · 예약자명 실물 확인

너는 **day `qa` 워커**다. **앞 맥락이 없다.** 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/roles/day/qa/role.md`(+ 같은 폴더).

## 대상

- **로컬 스택 `http://127.0.0.1:11040`**(코디가 띄움 · 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-bug-fix` 미커밋 코드 · `--migrate --scheduler --kos-demo` · KOS DEMO 지점 연결). **스택 시작 · 멈춤 · 재시작 · 코드 · 문서 수정 금지**(버그는 원인 file:line 만). 로그 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-bug-fix/.run/*.log`.
- 로그인 = 그 워크트리 `deploy/local.env` · `deploy/kos-demo.env` 의 데모 지점 계정(값 출력 · 옮기기 금지). 로컬 DB = `deploy/local.env` `DATABASE_URL`(스키마 `day_dev`) **SELECT 만**.
- 브라우저 = **Playwright headless Chromium**(데스크톱 폭 1440). 스크린샷 = `qa-1/` 폴더(시나리오 번호 이름).
- ⚠ 로컬 스택은 dev 와 **같은 KOS DEMO 지점 · 시스템 계정**을 쓴다. 오래 끌지 마라 — 시나리오가 끝나면 바로 보고(코디가 스택을 내린다).

## 기준

- 사용자 피드백 · 결정: `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/_RESUME.md` §1 · §2
- SPEC: `/Users/kknaks/orca/workspaces/mediness-mediness/day-bug-fix-spec/products/day/20-spec/`(007 고침 23 · 006 개정 ㉒ · 002 개정 ㊸)
- Issue 완료 조건: `gh issue view 358|359 -R MediSolveAIDev/CENTURION_DAY`
- 코드 검수가 넘긴 실물 목록: `review-code-1-report.md` 「QA 에 넘길 실물 확인 목록」 Q1 ~ Q6(같은 폴더)
- 사용자가 본 원래 화면(버그): 조사 `research-day-bug-fix.md` §3

## KOS 규칙

- **KOS 쓰기 최소.** 카드 · 상세 확인은 KOS DEMO 에서 동기화된 **기존 데이터를 읽기만** 한다.
- 버그 방문 = DEMO 고객 「홍길삼」(차트 573) **2026-12-10 방문**(같은 옵션 라라필 산 count 1 · 같은 옵션 줄 2 · 하나 수납필요 · 선불카드 결제). **읽기만** — 단계 버튼 · 귀가 · 수납 누르지 마라.
- 상태 조합(Q2 단계 × 수납필요)을 만들려고 KOS 에 수납필요 줄을 새로 만들어야 한다면 **하지 마라** — 로컬 DB 에서 그 조합이 이미 있는 오늘 방문을 SELECT 로 찾아 보고, 없으면 「실물 없음 — 시험(`test_reservation_detail_rules` · `test_reservation_care_rules`)으로 대신」으로 적는다.
- 다른 고객 · 예약 건드리지 마라. 새로 만든 것이 있으면 리포트에 적고 닫아라.

## 시나리오 (각 PASS / FAIL · 스크린샷 · 비고)

**A 수납(#358)**
1. 홍길삼 12-10 예약 상세 — 경고 「수납되지 않은 금액이 있습니다」 · 수납 정보 순서 = 상품 합계 → **선불 차감** → 할인 금액 · 수납 필요 = **108,900** · 선불 차감 273,900 · 수납 완료 0 · 바닥 줄 **[108,900원 수납]** 버튼(오늘 방문이면). 「시술 전」 이었던 두 번째 블랙필 = 지금 DB 상태대로.
   - 방문 날짜가 오늘(로컬 시계)이 아니면 버튼은 SPEC 대로 없음 — 그 사실과 날짜를 적고, 금액 · 경고 · 선불 차감만 판정.
2. 같은 방문 금액이 **원내 현황 탭 카드 · 원내 현황 화면(`/hospital-board`) · 고객 차트 미수납** 에서 같은지(고객 차트는 고침 1 로 바뀜 — 그 줄이 보여야 함).
3. 선불 거래 없는 다른 오늘 방문 하나: 「선불 차감 0 원」 줄 보임.
4. Q2: 로컬 DB 에서 (예약 · 접수 · 상담 단계 ∧ 수납필요 줄 있음) 오늘 방문 · (취소 · 노쇼 ∧ 수납필요) 방문을 SELECT 로 찾아 있으면 화면 확인(경고 · 버튼 / 없음). 없으면 위 KOS 규칙대로 적기.

**B 카드 · 바운스 · 예약자명(#359)**
5. 예약 현황 카드 — 1줄 `이름 | 국적` + [초진]/[재진] · 2줄 영어 이름(이름과 같으면 없음) · 3줄 담당자 왼쪽 · [수납 필요] 오른쪽 · 긴 이름 말줄임(국적 · 뱃지 보임) · `is_new` 모름 = 뱃지 없음 · 취소 · 노쇼 카드 [수납 필요] 없음 · 15분 짧은 카드 모양(잘림은 OQ-R56 — 캡처만). 표면 × 상태마다 캡처 1장(있는 데이터로 · 없으면 「데이터 없음」).
6. 끌기 유령 카드 · 예약 등록 미리보기(고른 고객 없음 = [초진] · 모름 고객 = 없음) — 미리보기는 등록 창을 열고 고객만 골라 보고 **등록하지 말고 닫아라**.
7. 예약 상세 이름 클릭 → 고객 차트가 상세 **위에** 뜸 · 닫으면 상세로 돌아옴 · 「준비중입니다」 없음.
8. 바운스: 예약 현황 · 시술 현황 · 원내 현황 · 고객 차트 · 설정에서 `getComputedStyle(document.documentElement|body).overscrollBehavior` · 루트 바탕색(= 셸 색, 흰색 아님) · 로그인 · `/q` · 약관 · `/agency` 는 지금 그대로(값 비교) · `.day-card__scroll` 판으로 넘김 동작 그대로. headless 라 실제 고무줄은 못 보니 「계산된 스타일 + 맥 실기는 사용자 확인」으로 적는다.

**그 밖**
9. 콘솔 오류 · 네트워크 4xx/5xx 0(의도한 것 빼고).

## 산출물

- 스크린샷 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/qa-1/`
- 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/qa-1-report.md` — 맨 위 표(시나리오 × PASS/FAIL · 스크린샷 · 비고) · FAIL 재현 절차 + 원인 file:line · 사용자 피드백 1 ~ 4 별 「고쳐졌나」 한 줄 · 만든 시험 데이터(있으면 · id 앞 8)

## 하지 말 것

코드 · 문서 수정 · 커밋 · 스택 건드리기 · 다른 고객 · 예약 쓰기 · prod · `~/.config/day/` · 비밀값 · PII 출력(id 앞 8자).

## 완료 보고

브리프 §9 두 명령(subject 「qa 완료: 로컬 headless 확인」).
