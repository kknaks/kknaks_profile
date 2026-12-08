# [designer] 원내 현황 시안 — 도면 + 오른쪽 사이드(직원 · 고객 탭) + 관리실 상세

너는 day `designer` 워커다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/designer/role.md`(+ 같은 폴더).
워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황`. ⚠ 맥락 없음 — 아래가 전부.

## 고칠 파일 — 한 파일만
- `orchestration/work/day-room-board/design/hospital-board-v2.html` **이 파일을 계속 고친다(새 버전 파일 금지).** 지금 = 평면도 + 방 이름만.
- 공유 데이터 `design/rooms-data.js` — 도면 배치를 아래 「도면 데이터」로 맞춘다(설정 시안 `settings-rooms-v4.html` 도 이 파일을 읽으니 설정 화면이 깨지지 않게).
- 가짜 데이터는 `design/` 안 새 js 하나(예 `board-data.js`)에 둬도 된다.

## 기준(먼저 읽기)
- **조사 리포트** `orchestration/work/day-room-board/survey-board-wire-report.md` — §1(와이어 요소 · 글자) · §3(방 칸 × 룸 타입 × 원천) · §6(장면 · 가짜 데이터 13항목).
- **결정** `orchestration/work/day-room-board/_RESUME.md` §2 맨 위 행들(12-07 · 원내 현황 시안 결정 · 자리 비움 · 고객 탭 하나로 · 기본값 통보) — 조사와 다르면 **결정이 우선**.
- 와이어 원본: https://claude.ai/artifact/2wEBhArH1YYceuy9K5HAqj (Artifact 도구 `action: read` · v4 = S1 직원 탭 · S1 고객 탭 · S3 관리실 상세)
- **디자인 기준판** `reference/2026-12-03-day-design/` — 셸 · 부품(kit.html 견본) 그대로 · 손 CSS 최소. 오른쪽 사이드 = 예약 현황 오른쪽 패널(`pages/reservation/` 쪽) 1:1 구조(위 흰 · 아래 회색 · 제목). 「현황」 메뉴 원내 현황 탭.
- 지금 예약 현황 원내 현황 카드(갈아 끼울 대상): CENTURION_DAY `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings/backend/day/templates/partials/reservations_parts.html` `inhouse_panel` · `inhouse_card`(읽기만).

## 도면 데이터(지금 로컬 서버 실제 배치 — 이대로)
4층 8 × 9. 칸(x,y 1부터): B-트윈2-1(3,1) · B-트윈2-2(4,1) · B-트윈3-1(5,1) · B-트윈3-2(6,1) · B-룸11~16(3~8,2) · 상담데스크(1,3 · 직원 타입 · 상담실장) · 코디데스크(1,4 · 직원 · 코디) · 접수대기(3,4 · 고객 타입 · 내원 상태 접수 · 귀가 대기 · 정원 20) · A-회복실2(7,4) · A-시술실2(8,4) · A-레이저실(2,5) · A-룸4(6,5) · A-시술실3(8,5) · A-룸1(1,6) · A-룸2(2,6) · A-룸3(3,6) · A-회복실1(4,6) · A-시술실1(8,6) · A-룸5~9(1~5,8) · A-회복실3(6,8) · A-트윈 1-1(7,8) · A-트윈 1-2(8,8). 위 방 = 「시술실」 혼합 타입 · 정원 1(트윈 2). **의국**(직원 타입 · 원장) 칸 하나를 빈 자리에 더한다(예 1,1). 구역 탭 = 4층 · 테스트12 · 미사용 · (QA 구역은 빼도 됨). 방 순서 = A-룸1 부터.

## 장면(주소 해시 #S1 ~ · 시연 막대 없음)
| 장면 | 내용 |
|---|---|
| S1 | 기본 · 오른쪽 「직원」 탭. 도면: 혼합 방 = 고객 카드(이름 · 상태 · n분 · 응대 중 실장 · 원장) · 2자리(트윈) · 빈 방 · 점유 유지 · 원장 호출 중 / 직원 방(의국 · 코디데스크 · 상담데스크) = 그 직무 오늘 출근자 이름만(「누가 있다」) / 접수대기 = 접수 · 귀가 대기 고객 |
| S2 | 오른쪽 「고객」 탭 — 기획 고객 탭(묶음 머리 `귀가 대기 n` · `시술 n` · `상담 n` · `접수 n` · 카드 3단: 발음 이름 + 성명 + 국적 + n분 / 상태 · 관리실 or 데스크 · 실장 · 원장 / 금액 · 수납 필요). **예약 현황 원내 현황 탭도 이것으로 갈아 끼운다** — 그 모습도 한 장면(S2b · 예약 현황 셸 오른쪽)으로 |
| S3 | 관리실 이름 누름 → 오른쪽 사이드 관리실 상세(고객 카드 + 시술 줄 + 이 방 직원 · [닫기]) |
| S4 | 직원 탭 「자리 비움」 누른 뒤 — 그 직원 줄 = 자리 비움 n분 + [복귀] · **도면 직원 방에서 그 사람이 빠짐** · 상담 중 · 시술 중 줄은 [자리 비움] disabled |
| S5 | 원내 고객 없음(글자는 기획에 없으면 비움) |

직원 탭 묶음 = **KOS 직무 이름 그대로**(가짜: 원장 · 상담실장 · 코디 · 간호 · 피부관리). 출근자 = `orchestration/work/day-staff-schedule/fake-schedule-2026-12.json` 의 오늘 날짜(2026-12-07) 출근자(이름 가짜 그대로). 고객 = 한국어 이름 · 시술 4개 이상 · 실명 금지. 방 없는 상담 대기 · 상담 고객은 도면에 안 넣고 고객 탭에만. 귀가 대기 = 방에서 빠지고 접수대기에.

## 지켜라
- 글자는 와이어 · 기획 글자 그대로 · **없는 글자는 짓지 말고 비움.**
- 기준판 부품 그대로(x-import · kit 부품) · 여백 · 시작선 · 잘림 · 경계선 직접 확인.
- 장면마다 1440 캡처 → `design/hospital-board-v2-S{n}.png`.
- 리포트 `orchestration/work/day-room-board/design-34-report.md`: 장면 · 결정과 다르게 한 곳 · 글자 출처 표 · 빈칸으로 둔 글자.

## 완료 보고 — 문구 변경 금지
> 핸들은 preamble 값이 맞다.
```bash
orca orchestration send --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_ede0282a-c6e0-4022-96c5-1681e1db222b --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "designer 완료: 원내 현황 시안" --body "장면 / 다르게 한 곳 / 빈 글자 / 리포트 경로"
orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[worker_done] designer 완료 — 원내 현황 시안. 상세는 인박스." --enter
```
- 막히면: `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] designer: <질문>" --enter`
