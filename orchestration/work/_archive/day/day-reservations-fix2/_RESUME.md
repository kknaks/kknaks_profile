
# 재개 노트 — day-reservations-fix2 (day)

**지금**: **마감**(사용자 12-01 「우리꺼 마감하자! 개념 스펙 이슈 등 다 마감 하자」) — spec-sync 1 완료(`5231c56a` · OQ-D72 ~ D76) → 검수 4 발주(`task_4b4a2677b8d8`) → #974 머지 → planner Delivery 마감(`planner-delivery-close-instructions.md` · `<MERGE_SHA>` 채움) → archive-work.sh(회고 초안 scratchpad `summary-body.md`) → 개념 4(새 usage-time-snapshot · shared-service-account-quota · 보강 external-write-queue · pending-write-action-guard · 맵 543 · 544 · 미커밋) → profile PR → 터미널 · 워크트리 정리
**앞**: code 1루프 발주(backend · frontend · mobile 같은 워크트리 층 나눔 · 순서 A → D → C → B · 건드린 테스트만 · 사용자 「남은 일도 계속」) · 작업 브랜치 = `origin/dev` `48f224c3` 로 맞춤(핫픽스 커밋 정리) · Delivery L2 receipt 미적용(사용자 몫)
**이전**: SPEC 1 완료(006 ⑰ · 007 고침 10 · 000 ⑥ · 002 ㉝ · 003 · 008) → 검수 1 WARN → 고침 1 → 검수 2 WARN(낮음 N1 한 줄) → 고침 2 → 사용자 SPEC 리뷰(글자 OQ 결정) → 고침 3 → 검수 3 WARN(N3 한 줄) · D71 결정 → 고침 4 완료(코디 확인 · lint 0 · 남은 OQ = 확인 안 됨 D50 · D54 · D64) → Delivery 1 완료: spec draft PR mediness#974 · Delivery CENTURION_DAY #306(A) · #307(B) · #308(C) · #309(D) — `delivery-plan:review`(L2 승인 = 사용자) → 승인 뒤 코드 발주 → spec PR(머지 안 함) → Delivery 이슈 4묶음 → WORK → 코드 · spec 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec`(`b24430dd`)
**다음**: planner 완료 → reviewer_doc 검수(같은 턴 자동) → 사용자 리뷰 → WORK · Delivery → 코드

세팅: `scripts/new-work.sh day day-reservations-fix2` · 설정 SSOT `config/projects/day.json`
코디handle: `term_3449d8b5-d098-4bc3-9004-d939faef4448`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- 코디(profile): `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약` · 브랜치 `kknaksss/day-예약`
- 코드(CENTURION_DAY) · 스펙(mediness) 워크트리: 아직 없음 — SPEC 발주 때 만든다(코드 base = `origin/dev` 최신에서)

## 1. 지금

- [~] researcher 조사 1 — 18건 고칠 자리 전수 · 스펙 영향 · 정할 것 · 실물 확인 필요
- [ ] 조사 검증 → 사용자 최종 판단만 묻기 → SPEC 개정(006 · 007 · 000 …) → reviewer_doc → WORK → 코드
- [!] KOS 데모 웹 예약 목록 깨짐 원인 = DAY `_funnel_body` 유입 `category ""`(`writes.py:289` · `mapper.py:272` 늘 None) → KOS `CODE_CATEGORY_UNSPECIFIED` → 11-30 KOS 번들 변환 throw. 데모 문제 행 12(IN_PROGRESS 1 · 취소 11). prod = 0028 · 빈 category 0건(코디 확인) — **7ed17b67 prod 배포에 이 버그 있음**. 핫픽스 = CENTURION_DAY#310 → dev 스쿼시 `48f224c3`(CI pass) · dev 배포 run 46390857923 success(18:30 KST · /login 200) · **prod 는 12-01 사용자가 이 sha 로**(사용자 「dev 배포까지만 · 나머지는 내가 상황 보고」) · ⚠ 작업 브랜치에 `649ca19b` 남음 — 묶음 코드 전에 `origin/dev` 위로 rebase(스쿼시라 경계 = 649ca19b) · 데모 데이터 12/12 바로잡음(취소 건도 부분 수정 됨 · 목록 전 기간 0행)
- [!] Delivery #306 ~ #309 L2 승인 = 사용자
- [!] 12(여권 스캔 국적 덮어쓰기) = **제외** — 사용자가 여권 정책 따로 확인 중(11-30)
- [!] dev DB 손 수정 1건: `identity_check` `6d8634e8`(윤승현 · 11-30 하루만 유효 · 사용자 지시)

## 2. 결정 (SoT)

### 피드백 목록 (2026-11-30 dev 실사용 · 사용자)

| # | 화면 | 고칠 것 | 결정 / 기본값 |
|---|---|---|---|
| 1 | 예약 현황 | 시간 행 1시간 → **30분**. 웹 · 앱 예약현황 탭 · /agency 시간 표 같이 | R41(1시간 · 11-27) 뒤집음 · R45 · R46 · R47 따라 바뀜 |
| 2 | 예약 현황 | 예약 등록 중 「새 예약」 자리 카드가 열 밖으로 넘침 | 새 카드도 열 폭 셈 · 5장 규칙에 넣음 |
| 3 | 예약 등록 | ① KOS 400 응답 본문을 `last_error` 에 ② 같은 고객 · 겹치는 시간이면 보내기 전에 막기 ③ 실패 outbox 정리 | ② 기본값 = 보내기 전 막기(문구는 시안 · 스펙에 없으면 비움) |
| 4 | 문진 /q | 국가번호 셀렉트(예약 등록 창 목록 그대로) · 휴대폰 공용 `phoneFormat` 자동 `-` · 보낼 때 숫자만 | OQ-D51(국가번호 빈 값) 같이 닫음 |
| 5 | 문진 /q | ① SNS(왓츠앱 · 카카오톡 …) 고르면 아이디 칸 ② 섹션 제목 `>>` 앞만 ③ 선택지 누르면 화면이 위로 튐 ④ 「없음」과 다른 답 동시 선택 금지(모든 복수 선택 질문) | |
| 6 | 예약 상세 | 건강정보 = 고객탭 「주의/불만」과 **같은 함수 · 같은 뱃지**. 그 함수가 KOS 문진 구조(`answers.answers[]` · `parentQuestionTitle` · `title`)를 읽게. 건강 항목만(과거 시술력 · 질환 · 복용 약물 · 알레르기 · 임신/수유 · 켈로이드 · 금속장치 · 지혈 장애) · 「아니오/없음」 뺌 · 이메일 · 메신저 → 연락처 줄 · 언어 · 통역 → 국적/통역 줄 · 방문 유형 · 원하는 시술 · 예산 = 상세에 안 보임 | OQ-D52(6개월 지난 옛 건강정보) 기본값 = 보임 |
| 7 | 예약 상세 | 신분확인 = **고객 단위**(한 번 확인이면 계속 O · 「그날」 창 없앰) · 미확인 외국인은 재진이어도 [여권 스캔] 보임(`revisit_within_year` 숨김 뺌) · 내국인 체크 그대로 | 기존 외국인 고객 = 나중 마이그레이션에서 KOS 여권 사진 보고 채움(이번 범위 밖 · 회고 §7) |
| 8 | 예약 상세 | 단계 넘김(접수 · 상담 대기 · 시술 대기 · 귀가) 느림: ① 서로 안 기다려도 되는 KOS 쓰기 동시에 ② 화면 먼저 넘기고 실패면 되돌림 ③ 방 배정 자동 완료를 체인에 바로 | ② 기본값 = 함(사용자 「엄청 느리게 넘어가」) |
| 9 | 이전 방문 카드 | 날짜 옆 작은 **접수 시각** · 줄 = 상담 · 시술 · 받은 시술 · **미진행**(취소 시술 · 흐리게 · 배지) · **수납** · **귀가 사유**(있을 때) | 상담만 / 시술만 하려다 귀가 / 결제만 을 카드로 가름 |
| 10 | 시술권 | 귀가 · 작업 취소가 KOS 에서 확인되면 그 고객 시술권 바로 다시 읽기(남은 회차 맞추기용) | 표시는 15 가 맡음 |
| 11 | 예약 등록 | 국가번호 고르면 국적 비었을 때 같은 나라로 채움 · 버튼 꺼진 이유 = 빈 필수 칸 표시(`resMissing` 방식) | |
| ~~12~~ | ~~여권 스캔~~ | ~~국적 덮어쓰지 않음(HKSAR MRZ = CHN)~~ | **제외**(11-30 사용자 — 여권 정책 확인 뒤) |
| 13 | 예약 상세 | [문진 QR] · [예약 변경] 등 보조 버튼(`day-res-dt__ss2`)이 꺼진 버튼처럼 보임 → DS outline | |
| 14 | 예약 상세 | 재진: 남은 시술권 표 · 「오늘」 체크 **하나라도** → **표 바로 아래** [시술만 진행] · 켜면 **오더 메모** 열림 · 안 켜면 상담 흐름 · 바닥 줄 [시술만 진행] 없앰 · 켜면 상담사 숨김 · 오더 메모는 [시술 대기] 때 `change-order-memo` 같이 · **남은 시술권 0 = 초진처럼 상담** | 사용자 흐름 설명(11-30) |
| 15 | 시술 목록 | **방문 스냅샷**: 이 방문에 작업 있으면 `visit_task` 스냅샷만으로 그림(시술명 · 묶음 이름 · 회차 · 상태) · 지금 시술권 안 읽음 · 다른 방문 작업 절대 안 봄 · 작업 만들 때 묶음 이름도 스냅샷에 · 작업 없는 방문(예약 · 접수)만 지금 남은 시술권 | 사용자 「방문에 대한 스냅샷 개념」 · 10-2 흡수 |
| 16 | 시술 목록 | 회차: 체크 안 함 = 쓴 횟수 `1/5` 검은색 · 체크함 = **이번 회차 숫자만 파란색** `2` + `/5` 검은색 · 끝난 방문 = 그 방문 회차 · 취소 = 쓴 횟수 그대로 | 사용자 11-30 |
| 17 | 원장 표시 | 이전 방문 카드 「시술」 = 그 방문 원장 **전부**(중복 없이) · **시스템 계정은 원장으로 안 셈**(간호관리 = 원장 없음) · 「시스템 원장」 글자 사람 화면에 안 보임 · KOS 집도의 칸에 시스템 계정 넣는 지금 동작은 그대로 | 사용자 「간호관리가 의사 없이 진행」 |
| 18 | 공통 | 같은 글자 토스트는 하나만(쌓임 금지) | |
| 19 | 문진 읽기 | KOS 문진 읽기(내부 · 공개 둘 다)가 **첫 제출**을 돌려줌 → **DAY 에 들어온 제출(`questionnaire_history`)이 정본** · KOS 읽기는 DAY 기록 없는 고객에게만 · OQ-D46 ③ 「받은 한 건 = 마지막」 전제 고침 | 사용자 「그렇게 가자」(11-30) · be-probe-1 4-R1 |

### 코디가 확인한 사실 (11-30 dev 로그 · DB)

- 3: 윤승현 첫 `reserve` 14:40:52 confirmed → 같은 고객 · 같은 15:00 · 같은 그룹 3번 = `HTTP 400 InvalidRequestException`(본문 안 남음)
- 7: [여권 스캔] 숨김 = `policies/reservation_detail.py:116`(1년 안 재진) · 판정 = `queries/reservation_treatments.py:53`(그날 창) → 재진 외국인은 영원히 미확인 · [상담 대기] · [시술 대기] 400
- 8: 시술 대기 클릭 14:55:37.9 → KOS 5개 차례로 37.7 ~ 42.4(4.7초) · 방 배정 자동 완료 47.1 큐 → 14:56:07 확인 · 상담 대기 15:12:07.3 → 10.3(3초)
- 10 · 15: `ticket` 에 방문 칸 없음 · `visit_task` 가 `visit_id` + `ticket_id` · 취소된 시술권을 다음 방문이 다시 씀(`1b6a786f` = 17:00 canceled + 17:30 done) · 화면이 시술권 → 작업으로 거꾸로 찾아 다른 방문 작업(취소)을 집음 · 동기화 전(15:31:06 열기) vs 뒤(15:31:27 판매 동기화) 같은 카드가 다르게 보임 · `product_title` 비어 있음
- 11: 버튼 꺼짐 = 국적 「선택」(필수)
- 13: 문진 QR 은 꺼진 게 아님(템플릿에 disabled 없음 · 15:09:29 요청 생김)
- 17: 15:00 방문 = 이건학 3개(`change-tasks-doctors`) · 소노초음파 1개 시스템 계정(간호관리)
- 12(제외): 고객 등록 `nationality: HK` 정상 → 15:08:54 앱 여권 스캔 저장 `passport_scan.py:230` 이 CN 으로 덮음

### 테스트 고객 (dev · KOS 데모 지점)

- YIM KIM LING SILVIA(customer `11c1f6ab`) — 11-30 15:00 초진 ~ 21:30 재진 여러 건 · 5회권 소진 · 국적 DB CN(12 때문 · 그대로 둠)
- 윤승현(customer `2073fe65`) — 앞 데이터 꼬임 · 실패 reserve outbox 3건 남음

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-11-30 | slug `day-reservations-fix2` · 위 18건(12 제외)을 이번 작업 범위로 | 사용자 「수정 사항들 보여줘」 → 「조사 보내 볼까」 |
| 2026-11-30 | 12 제외 | 사용자 「여권 정책 좀더 알아볼게」 |
| 2026-11-30 | 시술권 사용 여부 = 방문(작업) 스냅샷 | 사용자 「방문에 대한 스냅샷 개념으로」 |
| 2026-11-30 | 8 = **먼저 넘김**(누르면 다음 단계 모양 + 보내는 중 · KOS 실패면 되돌림 + [다시 시도]) — D52(결과 전 잠김) 뒤집음 | 사용자 선택(최종 질문) |
| 2026-11-30 | KOS 데모 실물 확인 13건 워커 보냄(쓰기 포함 · 시험 데이터만) | 사용자 「보낸다」 |
| 2026-11-30 | 코디 정정: 「화면이 다른 방문 취소 작업을 집음」 틀림 — 회차 · 남은 수를 **지금 시술권 상태**(방문 공유)로 셈이 원인(`policies/reservation_treatments.py:155`) · 묶음 이름 스냅샷 = `option_title` 이미 있음 | research-1 §15 · 코디 코드 확인 |
| 2026-11-30 | 실물 확인 결과(be-probe-1): KOS 는 같은 고객 **시작 · 끝 모두 같을 때만** 400(`errorProperties startDateTime:NotAvailable` · 개인정보 없음) → 부분 겹침 · 다른 그룹은 DAY 가 막음 · 문진 국가번호 `""` = **500 확정**(OQ-D51) · `"+82"` 는 KOS 고객 정보에 그대로 저장 → 숫자만 · `>>` 는 쪽 제목만 · 메신저 `subText` 는 `isSubText=false` 여도 저장 O · 「없음」 = 복수 질문 6개 첫 선택지 · `PROCEDURE_WAITING` 은 시술 작업 추가 2xx 뒤 / 방 지정은 작업 생긴 뒤 · 오더 메모 · 방배정 추가는 안 기다려도 됨 · 방배정 자동 완료는 단계 2xx 직후 OK · 작업 취소 → 시술권 AVAILABLE 0.13초 · 같은 시술권 id 재사용 = KOS 정상 · `productTitle` = DAY 가 안 보내서 빈 값(묶음 이름은 `option_title`) · ⚠ **문진 읽기 두 경로 모두 첫 제출을 돌려줌**(OQ-D46 ③ 전제 틀림) | `be-probe-1-report.md` |
| 2026-11-30 | 19(문진 읽기 = DAY 정본) 범위에 넣음 · SPEC 개정 발주 승인 | 사용자 「응 그렇게 가자」 |
| 2026-11-30 | 검수 1 = WARN(FAIL 0 · W12 · 참고 2) → 코디 기본값: W1 동시 op = 오더 메모 · 방 배정 추가 · **메모 실패는 뒤 op 안 막음 · 방 배정 추가 실패는 막음** · W2 자동 완료 = 단계 2xx ∧ 방 배정 추가 2xx · 체인 op 은 누를 때 쌓음 · W3 [다시 시도] = 실패 op 부터 남은 것만 · W12 보내는 중 다음 단계 버튼 꺼짐 · OQ 닫음 R49 · D55 · D56(화면 새 경로 없음 · 남은 실패 행 코디 손 정리) · D58 · D59(메신저 = 질문 제목 · 없음 아닌 선택지 전부) · D60(없음 ↔ 다른 답 서로 풀림) · D62 · D67 · D69 셈 · D70 · 121 · 남김 = 화면 글자 · 모양 OQ(D57 · D61 · D63 · D65 · D66 · D68 · D69 색) | `review-doc-1-report.md` · `planner-fix-1-instructions.md` |
| 2026-11-30 | **사용자 SPEC 리뷰**: 머지 안 함 · Delivery 이슈 발행해서 작업 · 이슈 = **큰 묶음 4개**(A 현황판 1 · 2 / B 쓰기 흐름 3 · 8 · 10 · 11 · 18 / C 상세 표시 6 · 7 · 9 · 13 · 14 · 15 · 16 · 17 / D 문진 4 · 5 · 19) · **테스트 = 건드린 부분만** · D57 = 문진 이메일 · 메신저 · 언어 · 통역 **상세에 안 보임**(고객 정보로 감 · 카드 간소화) · 건강정보 = **시술 주의 항목 뱃지만** · D61 = 고객 차트 「주의/불만」 뱃지 모양 · 글자 = 값만(`d61-customer-chart-badge.png`) · D63 `보내는 중…` · D65 · D66 · D68 · D69 = 코디 추천 | 사용자 11-30 |
| 2026-11-30 | OQ-D71 임신/수유 뱃지 글자 = `임신/수유` | 사용자 「추천으로 가자」 |
| 2026-11-30 | spec draft PR mediness#974 `0ed48665` · Delivery request baseline = origin/main `b24430dd` + target_delta · review_surface 첫 줄 = 계약 원천 #974 · `spec-baseline:pending`(harness 가 PR sha baseline 거절 — 앞 작업 #300 ~ 302 와 같은 방식) | planner 질문 → 코디 답 a |
| 2026-11-30 | 데모 KOS 유입 category 12건 바로잡기 발주(KOS `update-reservation` · IN_PROGRESS 1 → 수정일 목록 확인 → 취소 3 → 나머지 8) | 사용자 「지금 예약 현황이 안 열리는데 어떻게 고쳐」 |
| 2026-11-30 | 코드 검수 1 FAIL → 코디 결정: F1 화면 테스트 분리 + `test_screen_copy` 근거 2(frontend 이번만 경로 허용) · F2 **표 카드도 먼저 넘김**(BE `pending_action` · FE 카드 다음 모양 + `보내는 중…`) · W1 409 공용 처리 · W2 ① 복구 = [다시 시도]만(받아들임) ② 판정 = 이 방문 앞 [시술 대기] 이벤트 작업 · W3 받아들임 + 경고 로그 · W4 UX 가드 받아들임 · W5 서버 `dial_nations` 쌍 · W6 여권 스캔 outline 받아들임 | `review-code-1-report.md` · `code-fix-1-instructions.md` |
| 2026-11-30 | 정할 것 기본값(코디 · 통보): 30분 행 한 칸 70 · 오픈 전 늘림 · 회색 30분 단위 · 중복 막기 = DAY 화면 입구만(스레드 · ext 그대로 SPEC-008) · 신분확인 = 고객 마지막 기록 · 건강 항목 = 질문 제목 · 시스템만 = 빈칸 · [다시 시도] 토스트 안 합침 · 나머지 = research-1 §3 코디 기본값 열 | 사용자 「추천은 추천대로 · 최종만」 규칙 |

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| reviewer_doc(검수 1) | `term_60fff35a-d762-4048-a0f6-62afbdf58cc5` | `task_f2b2390a75e7` | `ctx_24bc41eaf6f3` | `day-reservations-fix2-review-doc-brief.md` | 완료 → `review-doc-1-report.md` WARN |
| reviewer_doc(검수 3) | `term_60fff35a-d762-4048-a0f6-62afbdf58cc5` | `task_aaf66f7262eb` | `ctx_64e39eadb730` | `review-doc-3-instructions.md` | 완료 → WARN(낮음 1 · 007:1165 잔여) |
| planner(Delivery 1) | `term_84c14d76-a6fe-4493-8ef6-6a927b924e4d` | `task_4b902dcd99b9` | `ctx_c482922481b6` | `planner-delivery-1-instructions.md` | 완료 → `delivery-1-report.md` |
| backend(code 고침 1) | `term_0fb2ac6d-b6e7-4620-bfd4-4041845b04fc` | `task_12180d47f58b` | `ctx_d07555ed3445` | `code-fix-1-instructions.md` | 완료 → `code-fix-1-be-report.md` · pure 34 · ruff OK(코디 직접) |
| backend(2루프 1 · L2 service) | `term_0fb2ac6d-b6e7-4620-bfd4-4041845b04fc` | `task_30fed58de03a` | `ctx_f8669c35dec1` | `code-loop2-1-instructions.md` | 완료 → 4 passed · check.sh 3 failed = frontend 진행 중 파일(최종 check 는 fe 끝난 뒤 코디) |
| frontend(2루프 1 · L2 하위 메뉴 · L3 이동) | `term_9a3ee249-8b0a-41de-b586-8b3d476acd10` | `task_6e044bf9d02f` | `ctx_7ed9339bc9e6` | `code-loop2-1-instructions.md` | 완료 → `code-loop2-1-fe-report.md` · 워커 check.sh 통과 · 코디 check.sh 진행 |
| backend(code 고침 5 · CI) | `term_0fb2ac6d-b6e7-4620-bfd4-4041845b04fc` | `task_dcdd4b6756fc` | `ctx_ae3b1b74ba01` | `code-fix-5-instructions.md` | 완료(보고 파일 없음 — API 끊김 · 코디 확인) |
| frontend(code 고침 5 · CI) | `term_9a3ee249-8b0a-41de-b586-8b3d476acd10` | `task_a1b7c7101b78` | `ctx_d969d811b3d9` | `code-fix-5-instructions.md` | 완료(보고 파일 없음 — API 끊김 · 코디 확인) |
| frontend(code 고침 4 · qa F-1 ~ F-3) | `term_9a3ee249-8b0a-41de-b586-8b3d476acd10` | `task_a41b5060ad2e` | `ctx_74ebf5c21b51` | `code-fix-4-fe-instructions.md` | 완료 → 화면 64 · JS 47 · architecture 395(코디 직접) → qa 재확인 2 |
| qa(로컬 headless 재현 1) | `term_59d9197f-a796-437f-8da0-f97153be7fb7` | `task_bc0c23b8cf64` | `ctx_e6cb7972091c` | `day-reservations-fix2-qa-brief.md` → `qa-1-instructions.md` | 완료 → `qa-1-report.md` PASS 13 · 부분 3 · 데이터 없음 1 · FAIL 1(기존 콘솔) · F-4 홍콩 시험 방문 KOS 접수 상태로 남음 · 스택 `127.0.0.1:11440`(워크트리 deploy/local.env = 정본 복사 + 포트 114xx · seed-demo) |
| backend(code 고침 2 · N2) | `term_0fb2ac6d-b6e7-4620-bfd4-4041845b04fc` | `task_4f7412043ac8` | `ctx_b3bc4741cf1d` | `code-fix-2-instructions.md` | 완료 → pure 19 · ruff OK(코디 직접) · architecture 395 |
| frontend(code 고침 2 · N1) | `term_9a3ee249-8b0a-41de-b586-8b3d476acd10` | `task_614d8630d37d` | `ctx_fa3c45655433` | `code-fix-2-instructions.md` | 완료 → `resSettle` 끝 ok · 실패 둘 다 `resRefresh()`(day.js:2744 · 코디 확인) · JS 47 |
| reviewer(코드 검수 2) | `term_46b5e425-59f1-420d-84bc-c6b1418936c9` | `task_4fddaf49e505` | `ctx_84dd569105a6` | `review-code-2-instructions.md` | 완료 → WARN(N1 표 카드 실패 되돌림 · N2 방 배정 중복) → 고침 2 |
| frontend(code 고침 1) | `term_9a3ee249-8b0a-41de-b586-8b3d476acd10` | `task_bec7cc8bfdf7` | `ctx_13bc50667114` | `code-fix-1-instructions.md` | 완료 → `code-fix-1-fe-report.md` · 화면 82 · architecture 395(코디 직접) |
| reviewer(코드 검수 1) | `term_46b5e425-59f1-420d-84bc-c6b1418936c9` | `task_dbb12ddf8777` | `ctx_d9225fa38542` | `day-reservations-fix2-review-brief.md` → `review-code-1-instructions.md` | 완료 → FAIL(F1 architecture · F2 표 카드 먼저 넘김) · WARN 7 |
| backend(code 1) | `term_0fb2ac6d-b6e7-4620-bfd4-4041845b04fc` | `task_26deb8855925` | `ctx_746f0ff8273a` | `code-1-be-brief.md` → `code-1-instructions.md` | 완료 → `code-1-be-report.md` · pure 108 passed · ruff OK(코디 직접) · **infra · 실물 = pending(로컬 Docker 무응답)** |
| frontend(code 1) | `term_9a3ee249-8b0a-41de-b586-8b3d476acd10` | `task_d23def9da1e4` | `ctx_f07ab7546e07` | `code-1-fe-brief.md` → `code-1-instructions.md` | 완료 → `code-1-fe-report.md` · 화면 pytest 87 · JS 154 · 미결 6(⑪ 툴팁 글자 · ⑯ 취소 current−1 = backend 확인 · 미리보기 출렁임 눈 확인) · 코디 관문 시험 = backend 끝난 뒤 |
| mobile(code 1) | `term_ca306d4d-786e-4870-9295-2dfb4e7dd856` | `task_4d72c9a18b26` | `ctx_436f1689cb46` | `code-1-app-brief.md` → `code-1-instructions.md` | 완료 → `code-1-app-report.md` · app/ 8파일 · 코디 flutter test 3파일 33 passed |
| backend(핫픽스 유입 category = FUNNEL) | `term_bb112517-6933-4595-bfdf-874859bb31c6` | `task_7a49a2b1def3` | `ctx_9291c0088403` | `be-hotfix-funnel-1-instructions.md` | 완료 → 커밋 `649ca19b` · CENTURION_DAY#310(→ dev · 브랜치 `kknaksss/day-funnel-category-hotfix`) · 코디 pytest 23 passed · ruff OK · 머지 · 배포 범위 사용자 확인 대기 |
| backend(유입 category 바로잡기 · KOS 쓰기) | `term_935419f1-899e-47b5-a174-906f7c3464de` | `task_87bd739e0a96` | `ctx_195f3c9475ca` | `be-kos-funnel-fix-1-instructions.md` | 완료 → 12/12 FUNNEL · 목록 0행(수정일 11월 · 방문일 11-20 ~ 12-10) |
| backend(KOS 웹 목록 오류 조사) | `term_935419f1-899e-47b5-a174-906f7c3464de` | `task_65b4b12d8c06` | `ctx_1b201af29ac3` | `be-kos-ui-crash-brief.md` → `be-kos-ui-crash-1-instructions.md` | 완료 → `be-kos-ui-crash-1-report.md` |
| planner(고침 3) | `term_84c14d76-a6fe-4493-8ef6-6a927b924e4d` | `task_99af20cbc544` | `ctx_3db063203f57` | `planner-fix-3-instructions.md` | 완료 → `planner-fix-3-report.md` · 새 OQ-D71 |
| planner(고침 2) | `term_84c14d76-a6fe-4493-8ef6-6a927b924e4d` | `task_bf087213a182` | `ctx_ab90177d8701` | `planner-fix-2-instructions.md` | 완료 → `planner-fix-2-report.md` |
| reviewer_doc(검수 2) | `term_60fff35a-d762-4048-a0f6-62afbdf58cc5` | `task_5d96f394666e` | `ctx_9de030559a97` | `review-doc-2-instructions.md` | 완료 → `review-doc-2-report.md` WARN(N1 낮음) |
| planner(고침 1) | `term_84c14d76-a6fe-4493-8ef6-6a927b924e4d` | `task_39f0bef96fe5` | `ctx_ad8ba7e75115` | `planner-fix-1-instructions.md` | 완료 → `planner-fix-1-report.md` |
| planner(SPEC 1) | 〃 | `task_c580b77c0a8b` | `ctx_374526910ee3` | `day-reservations-fix2-spec-brief.md` | 완료 → `planner-1-report.md` · 9파일 +299/−61 · lint day ERROR 0(코디 직접) · spec 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec` |
| backend(실물 확인 1) | `term_bb112517-6933-4595-bfdf-874859bb31c6` | `task_33cdd44da9e6` | `ctx_c00851708fca` | `day-reservations-fix2-be-brief.md` → `be-probe-1-instructions.md` | 완료 → `be-probe-1-report.md` · 코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2` (`7ed17b67` · 읽기만) |
| researcher | `term_a0514a9e-30fd-49ea-a98d-9812b147fa74` | `task_eb26f86eeb28` | `ctx_ad71f47eb162` | `day-reservations-fix2-research-brief.md` | 완료 → `research-1-report.md`(코디 검증: `ROW_MINUTES` · 시술 목록 쿼리 · 회차 셈 직접 확인 맞음) · run `run_7f3ae0c6d856` |

## 4. 산출물

- 리포트: `research-1-report.md` · `be-probe-1-report.md`(예정)

## 5. 이력 (최신이 위)

- `2026-11-30` 코디 세션 시작 · dev 실사용 피드백 수집 · slug 생성 · 조사 1 브리프
