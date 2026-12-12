# qa-2 — 로컬 실물 e2e 2 (사용자 피드백 2 F1~F6 · 해피콜 귀가 기준 · Playwright)

- 대상: 로컬 스택 `http://127.0.0.1:11440`(워크트리 `day-happycall-schedule` 미커밋 · 03:54Z 재시작본) · KOS DEMO 지점 · 헤드리스 Chromium(Playwright · 1440×900 · ko-KR · Asia/Seoul)
- 실행: 2026-12-12 12:56 ~ 13:27 KST · 스크립트는 scratchpad(레포 밖) · 스크린샷 `qa-shots/qa2-*.png`(48장)
- 스택 · 코드 · 문서 손 안 댐. KOS 쓰기는 코디 허락(12-12 「그렇게 진행해」 · 기존 시험고객 재사용) 범위 안에서만.

## 결과 표

| # | 판정 | 스크린샷 | 근거 |
|---|---|---|---|
| F1 원내 현황 고객 → 직원 3회 · 예약 현황 탭 셋 | **PASS** | `qa2-F1-board-cust-then-staff` | 원내: 3회 모두 「고객 현황」 선택 → 「직원 현황」 aria-selected=true · 직원 패널(`[data-day-hb-staff]`) 열림. 예약: here→staff→req→staff→here→req→staff 를 3회(21번 전환) — 매번 선택 탭 true · 그 패널 보임(실패 0) |
| F2 직원 현황 묶음 · 뱃지 | **PASS(팀 없는 묶음 = 확인 못 함)** | `qa2-F2-board-staff` · `qa2-F2-board-staff-side` | 묶음 순서 원장 1 · 상담실장 5 · 코디 3 · 간호 3 · 관리 2(빈 팀 없음). 표본 10명 DB(`staff.team/rank` + 직무) 대조: 상담총괄실장 직무 · rank chief 3명 = 뱃지 「총괄실장」, member 7명 = 뱃지 없음 — 일치. 묶음 안 순서 = 총괄 3명(이름순) → 팀원(이름순) 확인. 12월은 확정된 달이라 팀 없는 직원이 출근 명단에 안 나옴 → 「맨 끝 묶음 머리 없음」은 화면으로 확인 못 함 |
| F4 탭 글자 · 같은 내용 · 자리 비움/복귀 | **PASS** | `qa2-F4-board-tabs` · `qa2-F4-res-tabs` · `qa2-F4-res-staff` · `qa2-F4-res-staff-away` · `qa2-F4-res-staff-back` | 원내 「직원 현황 \| 고객 현황」 · 예약 「공지 / 예약 \| 고객 현황 \| 직원 현황」. 예약 직원 현황 묶음 · 이름 · 뱃지 = 원내와 완전히 같음(JSON 비교 true). 예약 직원 현황에서 코디 1명 [자리 비움] 0.33초 → 줄 「자리 비움 0분 · [복귀]」 · 원내 현황 새 창에서도 같은 상태 → [복귀] 0.31초 → [자리 비움]. DB `staff_away`: started_at 03:57:35Z · started_by = 로그인 계정 → ended_at 03:57:36Z · ended_by = 로그인 계정(열린 행 0) |
| F5 근무 설정 디자인 | **PASS** | `qa2-F5-local` · `qa2-F5-design` | 시안과 수치 비교: 머리 배경 둘 다 `rgb(251,251,251)` · 줄 높이 둘 다 48px(유형 8줄 · 같이 볼 팀 5줄) · 머리 정렬 left · 표 안 입력 상자 0 · 줄 순서 종일 · 오전 반차 · 오후 반차 · 오전 복지 반차(오전 복반) · 오후 복지 반차(오후 복반) · 휴무 · 대체 휴무(대휴) · 휴가 = 시안과 같음. 차이(피드백 범위 밖 · fe-fix-4 주의 3 그대로): 시안은 「같이 볼 팀」 칸이 x=433 에서 시작 · 로컬은 x=743(첫 칸 폭 넓음). 시각 칸은 DB 값 NULL 이라 빈 칸(시안은 10:00 등 예시 값) |
| F6-R 평소 행 | **PASS** | `qa2-F5-local` · `qa2-F6-wire-full`(와이어 R) | 칸 = 근무 유형 · 시작 · 끝 · 출근 · 뱃지 · 사용 여부 · [수정] — 「구분」 칸 없음 · 입력 상자 없음 · 시각 = 글자 · 뱃지 문구 = shortLabel(오전 복반 · 오후 복반 · 대휴 …) · 와이어 R 과 같은 틀 |
| F6-C 등록 | **PASS** | `qa2-F6C-time-combobox` · `qa2-F6C-category-open` · `qa2-F6C-dayoff-hides-time` · `qa2-F6C-dup-409-toast` · `qa2-F6C-filled` · `qa2-F6C-saved` · `qa2-F6C-after-reload` | [등록] → 표 맨 끝 입력 행 1 · [등록] 꺼짐 · [수정] 8개 모두 꺼짐 · 이름 빔 = [저장] 꺼짐. 시각 = DAY combobox(49개: 「선택」 + 00:00 ~ 23:30 · `input[type=time]` 0). 구분 펼침 8개(출근 · 오전 반차 · 오후 반차 · 오전 복지 반차 · 오후 복지 반차 · 휴무 · 휴가 · 대체 휴무). 휴무 고르면 시작 · 끝 · 출근 뱃지 셋 다 숨음 → 출근으로 되돌리면 다시 보임. 이름 「종일」 [저장] → **409** `X-Day-Error: conflict` · 오류 토스트 「요청이 올바르지 않습니다」 · 입력 행 · 값 그대로. 「QA 근무」 · 출근 · 10:00 ~ 19:00 · 「QA」 → **201**(sort 10 · isActive true · label QA) · 입력 행 닫힘 · 새로고침 뒤 9번째 줄 남음 |
| F6-U 수정 | **PASS** | `qa2-F6U-editing` · `qa2-F6U-cancelled` · `qa2-F6U-saved` | [수정] → 그 행 숨고 같은 자리 입력 행(이름 「QA 근무」 · 10:00 · 19:00 · 출근 · 문구 「QA」 미리 채움) · 다른 [수정] · [등록] 꺼짐. 오후 반차 · 「QA 오후」로 바꾼 뒤 [취소] → 행 값 · 뱃지 클래스 원래대로. 다시 바꿔 [저장] → **200** · 뱃지 클래스 `sc-k--on` → `sc-k--pm`(주황) · 문구 「QA 오후」 · 새로고침 유지 |
| F6-D 사용 여부 | **PASS** | `qa2-F6D-off` · `qa2-F6D-register-palette-off` · `qa2-F6D-register-palette-on` | 스위치 끔 → PUT …/active **200**(isActive false) · 행 `is-off` · 글자색 `rgb(62,62,62)` → `rgb(159,159,159)` · 새로고침 유지. 스케줄 등록(2027-01) 물감: 켬 = 9개(QA 근무 포함) → 끔 = 8개(QA 근무 없음) → 다시 켬 = 9개. 끈 상태 API: 조회 [저장] `POST /manage/schedule/2026-12/confirmations {number:1, cells:[12-31 · QA 근무]}` → **422** `X-Day-Error: invalid_request` + 오류 토스트 조각 · 확정본 v1 그대로(새 버전 없음) |
| T1 총괄원장 처음 직급 | **확인 못 함(계정 없음)** | — | 로컬 직무 목록에 「총괄원장」 직원 없음(대표원장 2 · 원장 3 …) |
| S-reg 스케줄 조회 · 등록 | **PASS** | `qa2-Sreg-view-2026-12` · `qa2-Sreg-register` | 조회 12월 확정 v1 · 칸 775 · 편집 물감 0 · 0.64초. 등록 2027-01 · 칸 775 · 물감 8(QA 근무 끈 뒤) · 0.61초. 페이지 오류 0 |
| H-1 설정 등록 | **PASS** | `qa2-H1-modal-filled` · `qa2-H1-items-machine-col` · `qa2-H1-list` | 「QA 해피콜」 · 해피콜 · 방문 후 1일 · 선택 진료항목 「쥬베룩」 1개 → POST **201** · 목록 「선택한 진료항목 1개」. 진료항목 표 「기기」 칸 `white-space: nowrap` 한 줄(긴 값은 말줄임) |
| H-2 [귀가 대기] → 줄 없음 | **PASS** | `qa2-H2-board-before` · `qa2-H2-board-after-home` | 방문 a11c65ef(쥬베룩 task `done`) 시술 현황 [귀가 대기] POST /home **200** 0.62초 → flow `procedure_done` · `happycall_line` **0** · 몇 분 뒤 다시 봐도 0 |
| H-3 귀가 → 줄 1 · 멱등 | **PASS** | `qa2-H3-modal` · `qa2-H3-home-dialog` · `qa2-H3-after-home-toast` | 예약 상세 [귀가 처리] → 확인 창(미수 11,000원) [귀가 처리] → POST …/discharge **200** 1.08초 → flow `completed` · 줄 **1개**(연락 12-13 = 방문 후 1일). 뒤이은 동기화 회차(~90초) 지나도 1개(같은 귀가가 KOS 다시 읽기로 다시 들어온 경우) |
| H-4 귀가 되돌림 | **PASS** | — (KOS 화면) | KOS 내원 단계 귀가 → 귀가 대기 → 5초 안에 DAY flow `procedure_done` · 그 줄(체크 안 됨) soft delete(`deleted_at` 04:18:02Z) |
| H-5 시술 취소 방문 강제 귀가 | **PASS** | `qa2-H5-force-home-dialog` · `qa2-H5-force-home-filled` · `qa2-H5-after-force-home` | 방문 ad74f6b1: KOS 쥬베룩 추가 → [시술 취소하기 › 취소하기] → DAY task `canceled` → 상담 대기에서 [귀가 처리](사유 필수 창 · 「QA 강제 귀가 시험」) → **200** · flow `completed` · 줄 **0**(그때 해피콜 「QA 해피콜」 사용 중) |
| F3 토스트가 모달 위 | **PASS** | `qa2-F3-res-modal-toast` · `qa2-F3-res-modal-toast2` · `qa2-H3-after-home-toast` · `qa2-H5-after-force-home` · `qa2-F3-hcs-modal-then-toast` · `qa2-F3-hcs-toast-then-modal` · `qa2-F3-custinfo-then-toast` · `qa2-F3-room-dialog-then-toast` · `qa2-F3-toast-then-room-dialog` | **실제 토스트**: 예약 모달 [접수] 2회(「접수했어요」) · [귀가 처리] 확인 창 3회(「귀가 처리했어요」) — 모두 모달 머리 위 · 어두운 배경 위에 보임(토스트 자리 popover open). 해피콜 설정 저장 · 고객 정보 [저장]은 성공 토스트가 없어(해피콜은 모달 닫힘 · 고객 정보 PUT 200 무토스트) 토스트 조각을 `#day-toasts` 에 넣어 확인: 해피콜 설정 모달 · 고객 정보(예약 모달 안) · 시술실 「구역 추가」 창 각각 「창 연 뒤 토스트」 · 「토스트 뒤 창 열기」(원래 버그 순서) 둘 다 토스트가 창 · 배경 위 |
| REG | **부분 — 콘솔 오류 1** | — | 브라우저: 의도된 409(F6-C) 콘솔 1줄 외에 **`The selector "find button" on hx-disabled-elt returned no matches!`** 1회(아래 재현). HTTP 4xx/5xx = 의도된 409 · 422 둘만(api.log 새 줄 625: 200 619 · 201 3 · 409 1 · 422 1). api · worker · scheduler · listener 로그 시작 뒤 새 줄 WARNING/ERROR **0** |

FAIL 0. 확인 못 함 = F2 팀 없는 묶음 · T1. 부분 = REG 콘솔 1.

### REG 콘솔 오류 재현(화면 · 로그 그대로)
1. `/board`(시술 현황) — 방 배정된 방문 카드(A-룸4 · 쥬베룩 「준비중」)
2. 시술 줄 체크(`[data-day-quick="<visitId>"]`) → [바로 시작 · 1건]
3. POST `/board/visits/{id}/quick-start` **200** · 카드 「간호관리 · 진행 00:05」 로 바뀜 — 그때 브라우저 콘솔 error: `The selector "find button" on hx-disabled-elt returned no matches!`

## 확인 필요 · 관찰(고치지 않음)
1. **해피콜 설정 이름 중복 허용**: 같은 이름 「QA 해피콜」 을 [등록]으로 한 번 더 저장 → 201(대상 「모든 시술」). 근무 유형은 같은 이름 409 인데 해피콜은 막지 않는다(SPEC 기준 확인 필요). 만든 것은 바로 끄고 삭제(아래 표).
2. 원내 현황 도면이 비어 있음 — 시술실 관리에서 4층 방 34개 전부 「비활성 방」(데이터). qa-1 때 화면도 같았음.
3. 근무 유형 409 토스트 글자 = 공용 「요청이 올바르지 않습니다」(be-fix-9 주의 그대로 · 「같은 이름」 안내 없음).
4. F5 「같이 볼 팀」 첫 칸 폭이 시안보다 넓음(fe-fix-4 주의 3).
5. KOS 쪽 내원 단계를 접수 → 시술 대기로 바꾸려 했을 때(진행할 시술 0 · 취소된 시술만) KOS 가 바꾸지 않음 — H-5 는 상담 대기로 우회.

## 만든 · 바꾼 · 되돌린 데이터

KOS DEMO(dev 와 공유):
| 무엇 | 시각(UTC) | 상태 |
|---|---|---|
| 예약 시험고객하나(No.746) 2026-12-12 14:00~14:30 4층/국내 — **DAY 방문 a11c65ef-3bc7-4a4f-9227-aadce0a0b9b5** | 04:03:18 | 접수(DAY) → 쥬베룩 1cc 시술 추가(추후수납 · 11,000원 미수) → 방 A-룸4 → 시술 대기 → DAY 바로 시작 · 종료(done) → [귀가 대기] → DAY [귀가 처리] → KOS 귀가 대기로 되돌림 → DAY [귀가 처리] = **귀가(completed) · 취소 불가 · 미수 11,000원 남음** |
| 같은 고객 정보 [저장](값 안 바꿈 · DAY 고객 정보 수정 → PUT customer 200) | 04:15 | 값 변화 없음 |
| 예약 시험고객둘(No.747) 2026-12-12 14:30~15:00 4층/국내 — **DAY 방문 ad74f6b1-0b34-438c-a568-8dfbd462f283** | 04:18:36 | 접수(DAY) → 쥬베룩 1cc 추가 → **시술 취소(오늘 진행 안 함)** → KOS 상담 대기 → DAY [귀가 처리](사유 「QA 강제 귀가 시험」) = **귀가(completed) · 취소 불가** |
| KOS 테스트 계정 · DAY 로그인 | 끝 | 둘 다 로그아웃. DAY 로그인 때 5기기 창 → 가장 오래된 세션 1개 로그아웃 |

로컬 DB만(`day_dev`):
| 무엇 | 상태 |
|---|---|
| 근무 유형 「QA 근무」(id 826e1073 · 오후 반차 · 10:00~19:00 · 문구 「QA 오후」 · sort 10) | **사용 안 함(끔)으로 남김** — 삭제 API 없음 |
| 해피콜 설정 「QA 해피콜」(id 6fd9b2d6 · 방문 후 1일 · 쥬베룩) | 끔 → **삭제** |
| 해피콜 설정 「QA 해피콜」 중복(id 4cd67490 · 모든 시술 · 관찰 1) | 끔 → **삭제** |
| happycall_line 53b7974b(a11c65ef · 연락 12-13) | H-4 에서 soft delete · 지금 살아 있는 줄 0 |
| 자리 비움 코디 1명 | [복귀]로 닫음(열린 행 0) |
| 2026-12 확정본 | 422 확인 요청은 거절 — v1 그대로 |

## 실측 시간(초)
자리 비움 0.33 · 복귀 0.31 · 조회 로드 0.64 · 등록 로드 0.61 · [접수] → 토스트 1.07 · [귀가 대기] 0.62 · [귀가 처리] → 토스트 1.08 · KOS 단계 변경 → DAY 반영 5초 안
