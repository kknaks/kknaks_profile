# 해피콜 / 리마인드 — 시안 정본 · 구현 인계 (2026-12-11)

새 세션은 이 문서부터 읽는다. 설계는 사용자와 닫혔고, 시안은 JS 로 실제 동작한다. 다음 단계는 **남은 결정 3개 → 스펙 → WP → 구현**이다.

- 작업 기록(결정 이력 · 발주 · 리포트 전부): `orchestration/work/_archive/day/day-happycall/` — 정본은 `_RESUME.md` §2 결정 표
- 코드 조사(dev `1a3741e8`): `orchestration/work/_archive/day/day-happycall/research.md`
- 기준 코드: CENTURION_DAY `origin/dev` `1a3741e8` · 시안 에셋 `assets/dev-62ae72a5/`

## 1. 시안 — 여는 법

브라우저로 파일을 그대로 연다(서버 불필요). 고친 뒤에는 ⌘⇧R.

| 화면 | 파일 | 무엇 |
|---|---|---|
| 관리 › 해피콜/리마인드(설정) | `pages/manage/manage-happycall.html` (+ `.js` · `.css` · `-data.js`) | 목록 · [등록] · [수정] 모달 · 주소 `#empty` = 0개 |
| 고객 › 고객관리(목록) | `pages/customer/happycall.html` (+ `.js` · `.css` · `-data.js`) | 목록 · 필터 · 오른쪽 사이드(기간 요약 · 방문 상세) |

## 2. 정해진 것 (요약 — 근거는 `_RESUME.md` §2)

### 설정 (관리 레일 › 헤더 탭 「해피콜/리마인드」 — 「직원 스케줄」 옆)
- 목록 칸: 구분 · 이름 · 주기 · 대상 · 사용 여부 · [수정]. 주기 표기 `방문 후 1일 · 7일` · 이어지면 `방문 후 1~7일` · 리마인드 `방문 3일 전`
- 모달(폭 720 · 몸 스크롤 없음 — 진료항목 표만 스크롤): 1줄 **이름\* · 구분 · 사용 여부** → **설명** → **주기** → **진료항목**
  - 구분 = **해피콜(방문 후 n일) · 리마인드(방문 n일 전)**
  - 주기 = 숫자 칸 하나(높이 28) + [추가] → 아래 태그 `방문 후 N일 이후` / `방문 N일 전` × · 숫자 순 · 중복 없음 · 0개면 저장 안 됨
  - 진료항목 = ○ 모든 시술 / ○ 선택 → 선택이면 `[검색 옵션 ▾ 전체·진료항목·시술·기기·약물][검색창]` 한 줄 · `[전체 | 선택]` 보기 탭 + 「n개 선택」 · 표(전체 체크 · 표기명/진료항목명 · 시술 · 기기 · 약물 · 용량)
- 대상 단위 = **진료항목(`treatment_item`)** FK. 같은 진료항목이 여러 해피콜에 들어가도 막지 않는다(막는 것 = 한 해피콜 안 중복)

### 생성 (해피콜)
- **귀가 대기(`procedure_done` · 시술 끝)** 때, 그날 **실제로 한 시술**(`visit_task.kind='procedure' ∧ status='done' ∧ treatment_item_id`)의 진료항목이 걸린 해피콜마다 주기별로 줄을 **미리** 만든다. 적용일 이후 귀가부터만
- 줄은 그날 작업 행을 **FK** 로 가리킨다(이름 복사 안 함 — 작업 행이 이미 스냅샷)
- 설정 변경은 다음 귀가부터 · 해피콜 끄면 체크 안 된 앞날 줄 지움 · 귀가 되돌리면 체크 안 된 줄 지움

### 고객관리 목록 (고객 › 헤더 탭 「고객관리」)
- 한 줄 = 고객 · 해피콜 날짜(같은 날 여러 해피콜 → 한 줄 · 체크 하나 · 데이터는 해피콜별) · 타입 칸 = 해피콜 이름 칩
- 고객 칸 = `이름 │ 국적` + 둘째 줄 영문 이름
- 기본 = 오늘 목록 · 방문일 기간을 고르면 그 기간 · H1~H4(`orchestration/work/_archive/day/day-chatting/design-feedback.md`) 유지
- **오른쪽 사이드 = 예약 현황 사이드와 같은 틀 · 같은 높이**
  - 탭 「기간 요약」: 날짜 줄 · 발송률 도넛 + 전체/발송/미발송/기한 지남(통계만 — 누르는 거르기 없음) · 해피콜별 · 리마인드별(전체/발송 막대 · 둥근 끝) · 회색 영역 = 미발송 카드(기한 지남 먼저)
  - 고객 이름 누르면 탭 「상세」 = **원내 현황 사이드 「상세」와 같은 마크업 · 클래스**(dev `hospital_board_side/detail.html` — 사본 `orchestration/work/_archive/day/day-happycall/code-ref/`). 머리 「방문 상세 [닫기]」 · 고객(성별·나이 · 차트·재진 · 유입/에이전시 · 담당) · 연락(전화 · 보조 · SNS · 이메일 · 언어/통역 · 마케팅 수신 · 정보성 수신 = 동의 파랑 / 미동의 빨강 뱃지) · 직원 메모(중요 먼저 → 최신 · 0개 = 「직원 메모가 없어요」) · 시술 내역(방문별 · 「이번 방문」 태그) · 빈 값 = 「없음」 · **특이사항 · 주민번호 · 여권번호 없음**

## 3. 코드 원천 (research.md 요약)

| 무엇 | 원천 |
|---|---|
| 진료항목 · 검색 칸 | `treatment_item.title · code` · `treatment.name` · `treatment_item_medicine → medicine` · `treatment_item_machine → machine` · 용량 `unit_type · unit_value`. DAY 는 **상품 옵션 · 구성에 쓰인 진료항목만** 받는다(dev 226) |
| 그날 한 시술 | `visit_task`(외부 id = 일정:sequence · 같은 DAY id upsert · 사라지면 `deleted_at`) · 코스도 작업마다 진료항목 1개 |
| 귀가 입구 | 단계 쓰는 곳 셋 — `emr/sync_schedules.py` `apply_schedules` · `services/board_transactions.py` `_flow`(연결 병원은 `write_stage.apply` 재생) · `ext_charty`(상담만). 공통 = `visit_flow_log` · 같은 방문 두 번 들어옴 → 멱등 필요 |
| 상담실장 | 상담 기록 상담사(고객 목록 규칙 `queries/customers.py:354`) |
| 유입 · 에이전시 | 방문 `visit.funnel_id` 없으면 고객 `customer.funnel_id` → `funnel` · `agency.funnel_id` 와 같으면 에이전시(1:1) |
| 연락 · 동의 | `customer.phone_* · additional_phone_* · email · sns_type · sns_account_id · language · agreed_marketing · agreed_informational` · 통역 `visit.interpreter_language_code` |
| 직원 메모 | `customer_memo`(body · important · author · created_at) |
| 정해진 시각 작업 | 없음(taskiq 간격만) — 매일 주기는 귀가 때 미리 만든다 |

## 4. 남은 결정 — 스펙 전에 사용자와

1. **리마인드 생성 시점** — 예약이 잡힐 때? 예약 변경 · 취소 · 노쇼 때 줄은?
2. **목록의 같은 방문 여러 줄** — 추천: 칩에 주기(`필러 해피콜 · 방문 후 7일 이후`) · 아직 날짜가 안 온 줄 숨김. 타입 필터 = 해피콜/리마인드 구분. 목록에 리마인드 샘플 줄 넣기
3. **「발송」의 뜻** — 지금은 직원 체크만(실제 문자 · LINE 발송 없음). 이대로인지
4. 작은 것: 목록 상담실장 빈 칸 「—」 → 「없음」? · 동의 라벨 「마케팅 수신」 그대로? · 시안 전용 사정(정적 도우미 때문에 고객 이름 = href 없는 버튼 — 코드는 링크 + 클릭 가로채기)

## 5. 다음 순서

1. §4 결정 → 2. 스펙(mediness `products/day/` · planner → reviewer · 최초 Delivery = pending baseline) → 3. WP(백엔드: 테이블 5 · 생성 함수 · 귀가 입구 셋 / 프론트: 화면 셋) → 4. 구현(dev 최신 sha 위 워크트리) → dev 배포 → 사용자 실물 확인

테이블 초안(스펙에서 확정): 해피콜 종류(이름 · 설명 · 구분 · 사용 여부 · 대상 전체/선택) · 종류-주기(n) · 종류-진료항목(FK · 종류 안 유일) · 해피콜 줄(방문 · 날짜 · 체크한 사람 · 시각) · 사유(줄 ↔ 종류) · 항목(줄 ↔ 그날 작업 FK).

## 6. 시안 작업 이력

1판 정적 → 2판 모달 반려 → 3판 관리 레일 · JS → 4판 주기 태그 · 검색 한 줄 → 5~6판 기간 요약(예약 현황 사이드 틀) → 7판 팝업 반려 → 8판 원내 현황 「상세」 스타일. 이후 코디 직접 수정(숫자 칸 28 · 태그 글자 · 보기 탭 · 통계 · 막대 · 높이 · 국적 · 동의 뱃지 · 없음 · 방문 상세). 리포트 `orchestration/work/_archive/day/day-happycall/design-{1..8}-report.md`.

**교훈**: 「X처럼 / 스타일」이면 그 화면의 dev 템플릿 · 실물을 먼저 열어 마크업 · 클래스를 그대로 쓴다. 시안은 JS 로 실제 동작하게. 사용자 지적을 추천으로 덮지 않는다.
