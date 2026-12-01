# planner-spec-sync-1 결과 보고 — 코드 · QA · 2루프에서 정한 것을 SPEC 에 (PR mediness#974)

## 상태: done

- task `task_00b186900cb5` · dispatch `ctx_85d84315cb0f`
- 코드 근거 = CENTURION_DAY `eeca5301`(#312 · origin/dev 조상) · `712eecd2`(#311) · `48f224c3`(#310)

## rebase · 커밋

- `origin/main` `4f3177c3`(briefings) 위로 rebase 했다. 충돌은 없었다.
- rebase 로 앞 두 커밋 sha 가 바뀌었다 → push 는 `--force-with-lease` 로 했다.
  - SPEC 커밋 `0ed48665` → `15d2bdf0`
  - Delivery 발행 커밋 `c3f971f4` → `a2628e5d`
- **새 커밋 `5231c56a`**(spec-sync 1) · #974 에 push(draft 그대로 · 머지 안 함)
- ⚠ Delivery #306 ~ #309 계약 원천 줄은 옛 sha `0ed48665` 를 가리킨다.
  - 내용은 같지만 브랜치 위 sha 가 바뀌었다.
  - 머지 뒤 v2 재결속 때 새 main SHA 로 바뀐다.
  - 그 전에 원천 줄을 바로잡을지는 코디 판단이다.

## 고친 줄 (파일:줄 · rebase 뒤 기준)

### spec-006

| 줄 | 고친 것 |
|---|---|
| :57 | 머리 「spec-sync 1」 문단 — ① 2루프 L3(R47 뒤집음) ② L2 가리킴 ③ F2 `pending_action` |
| :179 | 「원내 현황」 탭 행 · 카드 누르기 → 표 그 카드로 이동 |
| :300 | U-8 「카드 누르기 = 동작 없음」 취소선 → L3 동작 |
| :779 · :795 | 기획안 · 시안 다른 곳 표의 「동작 없음」 → 이동 |
| :648 ~ :650 | 케이스 3줄(다른 날짜 · 필터로 흐림 · F2 카드) |

L3 근거: `day.js:4293-4322`(`resFocusCard` · 필터 흐림이면 return · `scrollIntoView` center · `RES_FLASH_MS` 1600 `:2523`)

### spec-007

| 줄 | 고친 것 |
|---|---|
| :42 | 머리 「spec-sync 1」 문단 |
| :388 | U-11 우클릭 [동행 추가] → 하위 메뉴 후보 체크(옛 줄 취소선 · 모달 「동행」 줄 그대로) |
| :546 | API 표 새 행 `GET /reservations/visits/{visit_id}/companions`(조각 · 403 · 404) |
| :740 | KOS 쓰기 W3 행 — 유입 `category` = 늘 `"FUNNEL"`(핫픽스 #310 · W4 같은 함수) |
| :884 ~ | §3 새 절 「spec-sync 1 — 코드에서 정한 것」(아래) |
| :1016 ~ :1023 | 케이스 8줄(L2 셋 · W1 · W2 · N2 · F-3 · 핫픽스) |
| :1181 | §5 새 절 「spec-sync 1 — 알고 감 · 다음 작업」 OQ-D72 ~ D76 |

**§3 새 절에 든 것**

| 항목 | 근거 |
|---|---|
| F2 표 카드 먼저 넘김 | `policies/reservations.py:289` · `reservations_parts.html:91` |
| 보내는 중 모달 · 꺼진 ✓ | `reservations_detail.html:296` · qa-1 F-2 |
| 신분증 확인 뒤 값 유지 | `day.js:2671` · F-3 |
| 겹침 409 = 토스트 없음 · `X-Day-Error` · `HX-Reswap none` · 옮기기 제자리 | `web_errors.py:199` · `board_messages.py:45` |
| 판정 = UX 가드 | `queries/reservation_detail.py:296` · W4 |
| 다시 누름 판정 ⓐ ⓑ ⓒ | `queries/reservation_treatments.py:299` `chain_made` · `:317` `room_assign_made` · W2 · N2 |
| 체인 자동 완료 못 쌓음 = 경고 로그 | `services/board_room_assign.py:461` · W3 |
| 등록 창 `dial_nations` | `services/reservation_detail.py:333` · `reservations_book.html:60-63` · W5 |
| 유입 `"FUNNEL"` | `emr/kos/writes.py:102` · `:297` |

### spec-002 · 003 · 000 · log

| 파일 | 줄 | 고친 것 |
|---|---|---|
| 002 | :57 | 「spec-sync 1」 문단 — 체인 자동 완료 못 쌓음 = 경고 로그 · 규칙 41 이 맡음 · 유입 `"FUNNEL"` · 이미 빈 값으로 저장된 KOS 예약 정리 = 밖 |
| 003 | :96 | 앱 JSON 카드 `pendingAction` 실림 · 앱은 안 씀 · L2 · L3 = 앱 몫 없음 |
| 000 | :64 | 새 칸 · migration 없음 · outbox 읽기만 늘어남 |
| log | :17 | spec-sync 1 한 줄(R47 뒤집음 이력 포함) |
| 20-spec.md | — | 최종 수정 날짜만 |

## 남긴 OQ (열린 채 · 근거 경로)

| OQ | 무엇 | 근거 |
|---|---|---|
| OQ-D72 | 409 반영 대기 잠금에 화면 신호 없음 | `loop2-feedback.md` L1 |
| OQ-D73 | 20:00 이후 [+] vs 등록 창 시간 목록 19:45 끝 | `qa-1-report.md` O-1 · O-2 |
| OQ-D74 | 외국인 초진 웹 신분확인 경로 없음(여권 스캔 = 앱만 · 접수에 귀가 · 취소 없음) | `qa-1-report.md` #9 · F-4 |
| OQ-D75 | 12 여권 스캔 국적 덮어쓰기(HKSAR MRZ = CHN) | `services/passport_scan.py:230` · 사용자 확인 중 |
| OQ-D76 | 기존 외국인 고객 신분확인 = 마이그레이션 때 KOS 여권 사진 | `_RESUME.md` 피드백 7 |

- 확인 안 됨 OQ-D50 · D54 · D64 는 그대로 남겼다.

## lint

- `python3 scripts/lint-pipeline.py --strict` → **0 error · 263 warning**
- **products/day = ERROR 0 · WARN 0**
- 나머지 WARN 은 다른 제품에 이미 있던 것이다(무관).

## 지키지 않은 것 없음

- 결정을 다시 열지 않았다 · 새 화면 글자 없음 · 코드 · 머지 · draft 해제 안 함
- 「알림 · 글자」는 지금 코드 글자 그대로만 적었다(`보내는 중…` · 「같은 시간 예약 없음」 = 기존 모달 글자)
