# 설정

레일 메뉴 「설정」(`backend/day/menu.py`) 자리 — d3a54894 에 웹 화면이 없다(링크 없는 메뉴). 아래는 **시안 re1**(2026-12-06 · designer 워커 · 실제 템플릿 렌더 아님). 앞 판(표마다 입력 상자 — DB 덤프)은 반려되어 덮어썼다.

- 「설정」 = 병원이 자기 DAY 를 운영하는 설정(사용자 12-06). 연말 KOS 분리 대비 — **화면 틀은 하나, 상태 둘**:
  - 기본(편집) = DAY 가 주인 — **읽기 화면이 기본**(글자 · 배지 · 칩 · 요약). 고치기는 「수정」 · 「추가」 · 항목 클릭으로 여는 **항목 단위 모달**(`ms-modal` + 예약 등록 창 `day-res-bk__*` 입력 폼 모양). 삭제는 수정 모달 왼쪽 아래 하나
  - `-kos` = 지금 — 같은 읽기 화면 + 맨 위 배너 하나(`KOS 연동 · 마지막 동기화 …`). 추가 · 수정 버튼과 항목 클릭이 **없다**(잠긴 버튼을 깔지 않음)
- 셸 = `pages/customer/customers.html` 셸 그대로 · 레일 「설정」 `aria-current` · 설정 안 6화면 = **헤더 탭**. `-kos` 화면끼리 잇는다.
- 값 = `data/natural/*.json` 그대로(운영 기준값만 코드 기본값). 빈 값 = 「—」(`day-empty-value`).
- 클래스 = `assets/medikit.css` · `assets/day.css` 에 있는 것만 · `<style>` · `style=""` 0 · 모달 밖 입력 상자 0.
- 스크린샷 = `_check/settings/<파일>.png`(file:// · 1440 폭 · 내용 높이).

## 화면 × 상태

| # | 화면 | 편집(읽기 기본) | KOS 연동 | 편집 장면(모달) |
|---|---|---|---|---|
| 1 | 병원 정보 · 운영시간 · 휴무 | [settings-hospital](settings-hospital.html) | [settings-hospital-kos](settings-hospital-kos.html) | [병원 정보 수정](settings-hospital-edit.html) · [운영 시간 수정](settings-hospital-hours.html) · [휴무 추가](settings-hospital-dayoff.html) |
| 2 | 구역 · 방(구역별 방 칩) | [settings-rooms](settings-rooms.html) | [settings-rooms-kos](settings-rooms-kos.html) | [구역 수정](settings-rooms-zone.html) · [방 수정](settings-rooms-edit.html) |
| 3 | 예약 그룹 — 그룹 · 규칙 목록 | [settings-groups](settings-groups.html) | [settings-groups-kos](settings-groups-kos.html) | — |
| 3 | 예약 그룹 — 그룹 상세(국내) | [settings-groups-detail](settings-groups-detail.html) | [settings-groups-detail-kos](settings-groups-detail-kos.html) | [그룹 정보 수정](settings-groups-edit.html) · [정원 · 운영 시간 수정](settings-groups-capacity.html) |
| 3 | 예약 그룹 — 규칙 보기(이력 접힘) | [settings-groups-rule](settings-groups-rule.html) | [settings-groups-rule-kos](settings-groups-rule-kos.html) | — |
| 4 | 고객 · 유입 분류(칩) | [settings-customer](settings-customer.html) | [settings-customer-kos](settings-customer-kos.html) | [고객 분류 수정](settings-customer-edit.html) |
| 5 | 동의서 양식(분류별) | [settings-agreements](settings-agreements.html) | [settings-agreements-kos](settings-agreements-kos.html) | [양식 수정](settings-agreements-edit.html) |
| 6 | 운영 기준값 | [settings-ops](settings-ops.html) | [settings-ops-kos](settings-ops-kos.html) — 지금 주인은 env · 스크립트(배너 없음 · 수정 없음) | [운영 기준값 수정](settings-ops-edit.html) |

결과 보고 · 사용자 확인 목록: `orchestration/work/day-design-baseline/design-settings-report.md`.

