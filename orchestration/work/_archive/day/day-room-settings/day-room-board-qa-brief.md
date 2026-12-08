# [qa] 로컬 e2e — 설정 「시술실 관리」 · KOS 데모 지점 실물 (Delivery #335 A6)

너는 **day `qa` 워커**다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/qa/role.md`(+ 같은 폴더).

워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings` — **읽기만**(미커밋 변경 = 이번 구현). ⚠ 맥락 없음 — 아래가 전부.

## 환경(코디가 준비함 — 켜고 끄지 마라)
- DAY 로컬 = `http://127.0.0.1:11240`(이 워크트리 코드 · `--kos-demo` · scheduler 켬 · migration 0041 적용). 로그 `.run/`(읽기만).
- 로컬 DB = `deploy/local.env` 의 `DATABASE_URL` — **SELECT 만**(zone · room · room_type · room_type_job_role · external_outbox · event_log · external_ref).
- KOS = **데모 테넌트**(`deploy/kos-demo.env` 의 `KOS_WEB_BASE`). 로그인 = `~/.config/day/dev-login.local.json`(KOS 데모 직원 계정 · 값 출력 금지) — DAY 로그인 · KOS 웹 로그인 둘 다. 실 명동점 · prod · dev 서버 금지.
- 화면 = `/settings/rooms`(설정 헤더 탭 「시술실 관리」).

## 기준
- 스펙 `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-settings-spec/products/day/20-spec/spec-010-room-settings.md`(장면 S1 ~ S12c · 케이스 표 · OQ-RS-1 · 2 · 3 · 5)
- 시안 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/design/settings-rooms-v4.html`(장면 해시 `#S1` ~ `#S12c` — 실제 화면과 나란히 캡처해 비교)
- 구현 리포트 같은 폴더 `be-1-report.md` · `fe-1-report.md`

## 시나리오
| # | 할 것 | 기대 |
|---|---|---|
| E1 | 화면 열기 · 구역 탭 · 도면 · 사이드바 | 시안 S1 구조 · 방 칸 평문 · 기존 방 = 「도면에 놓지 않은 방」 |
| E2 | 구역 추가(이름 `QA구역-1207`) | KOS 데모 get-zones 에 생김 · 구역 순서 끝 · DAY zone + external_ref |
| E3 | 그 구역에 방 추가 2개(`QA방-1` · `QA방-2` · 타입 혼합 · 정원) | KOS create-room · **순서 맨 끝** · DAY room + 칸 · 6초 안 결과 |
| E4 | 방 이름 바꾸기 + 타입 · 정원 같이 저장 | KOS 이름 반영 · DAY 타입 · 정원 한 번에 · **OQ-RS-2**: KOS 방 분류값(roomCategoryIds) 그대로인지 |
| E5 | 방 순서 끌기 · 구역 탭 순서 끌기 | KOS reorder 반영 · **OQ-RS-3**: 구역 방 전부를 보냈는지(outbox body) |
| E6 | 도면에 놓기 · 옮기기 · 크기 · 겹침 막힘 · 구역 크기 줄이기 막힘 | DAY 만 저장(큐 없음) · 막힘 문구 = 시안 |
| E7 | 룸 타입 추가 · 직원 / 고객 / 혼합(혼합 = 배치 직원 + 내원 상태 두 줄) · 쓰는 방 있는 타입 삭제 막힘 | 스펙대로 |
| E8 | 방에 「직원」 타입 → 예약 상세 접수 관리실 · 시술 현황 방 옮기기 목록에서 빠짐 · 타입 없는 기존 방은 그대로 보임 | 배정 목록 거름 |
| E9 | 막는 동작(방 삭제 · 방 구역 옮기기 · 구역 기본 바꾸기) 입구 없음 | 화면에 없음 |
| E10 | **OQ-RS-1**: 로그인 직원 직무로 KOS 방 편집이 되는지(E2 · E3 결과) · **OQ-RS-5**: 재현 가능하면 기록, 아니면 「미확인」 | 기록 |

KOS 에 만든 방 · 구역은 지울 수 없다(KOS 삭제 경로 없음) — 이름에 `QA` 를 붙이고 리포트에 목록으로 남겨라. 그 밖 새 데이터를 KOS 에 만들기 전엔 [질문].

## 할 것
- 헤드리스 Playwright(1440x900 · ko-KR · 워크트리 밖 scratchpad) · 단계마다 스크린샷 → `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/qa-shots/` · DB 근거.
- 끝: **KOS 웹 로그아웃 · DAY 로그아웃**(KOS 계정 동시 로그인 5대 한도).
- 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/work/day-room-board/qa-1-report.md`: 판정표(PASS/FAIL/미확인) · OQ-RS-1 · 2 · 3 · 5 결과 · 스크린샷 목록 · KOS 에 남은 QA 데이터 목록 · FAIL 재현 절차.

## 하지 말 것
레포 파일 수정 · 커밋 · 스택 · docker 켜고 끄기 · DB 쓰기 · dev/prod 서버 · 명동점 · 값 · 토큰 출력.

## 완료 보고 — 문구 변경 금지
> 핸들은 preamble 값이 맞다.
```bash
orca orchestration send --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_52add66e-51b5-45b5-86f8-3299d1f53764 --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "qa 완료: 시술실 관리 e2e <판정>" --body "판정표 요약 / OQ 결과 / FAIL / 리포트 경로"
orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[worker_done] qa 완료 — 시술실 관리 e2e <판정>. 상세는 인박스." --enter
```
- 막히면: `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] qa: <질문>" --enter`
