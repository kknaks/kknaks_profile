# planner spec-sync 3 결과 보고 — #318 뒤 커밋이 계약에 더한 것 · 마감 상태(PR mediness#977)

- 작업: day `planner` · task `task_75e6e9f89cc5` · dispatch `ctx_79c52f62c7d9` · 2026-12-02
- 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec`
- **rebase**: `origin/main`(`83657c54` · 1 커밋 뒤) 위로 — 충돌 없음 · 앞 커밋 5개 새 sha(`432d3a6c` spec-sync 1 · `c0491f6c` spec-sync 2 · `e8f429c2` 개정 ③)
- **커밋 `ef6138e7`** · `kknaksss/day-write-transaction-spec` push(`--force-with-lease` — rebase 때문) · remote = HEAD 확인 · #977 draft 그대로 · 머지 안 함
- 코드 정본: CENTURION_DAY dev 스쿼시 `03262824`(브랜치 `3e773f94` 와 트리 같음 — `git diff 3e773f94 03262824` 빈 값) · 읽기만

## 상태: done

## 고친 줄 (브리프 항목별)

| # | 파일 · 자리 | 내용 |
|---|---|---|
| 1 고침 8 | `spec-000` §2.2.6 머리 새 줄 「**읽을 일정**」 | `bound` → 본문 `scheduleId` → `id`(`write_confirm.py:88` `schedule_of`) · 없으면 그 방문에 묶인 KOS 일정(`external_ref` visit · 방문 하나일 때만 · `:155` `_linked_schedule` · `:120`) — 상담사 바꾸기가 이 경우 · 새 예약 = 묶은 행(`outbox_delivery.py:608` `_bind_created` · `:672` `bound_expect`) |
| 2 고침 9 | `spec-000` §2.2.2 새 단락 「**시스템 계정 토큰 = 공유 토큰만**」 · `spec-001` 규칙 9 ⓑ · ⓔ · 머리 개정 ⑱ spec-sync 3 | 사진 가져오기(`visit_photo_kos.py:187`) · 예약 쓰기 어댑터(`reservation_book.py:23`) 포함 모든 시스템 경로 = `shared_adapter_for` · 새 sign-in 안 만듦 · 같은 클라이언트 동시 401 다시 받기 1회(`client.py:361 · :384` `rejected`) |
| 3 고침 10 | `spec-000` §2.2.6 끝 새 줄 「**밀려남**」(표 3행) | `consultation_overtaken`(:167) · `memo_overtaken`(:222) · **`call_overtaken`**(:250 · READY · DONE + 호출 전에 없던 집도의 · 전부 · `doctors_from` = `board_calls.py:105` · `call_writes.py:8`) · 적용 세 곳(`write_confirm.py:143` · `outbox_rules.py:157` · `outbox_confirmation.py:122`) · W2 신선도 줄 · **W1 알고 감**(미리 붙은 원장 선수락 = unknown 180초 · 그동안 409 · 사용자 12-02 「그대로」) · 다른 작업 쓰기는 넓히지 않음 |
| 4 토스트 | `spec-000` §2.2.5 새 줄 「**쓰기 원칙 오류 글자**」 표(6행 = `toast-1-instructions.md` 표 그대로 · 코드 `74fc1da5` 글자와 대조 일치) · OQ-W-5 닫음 · §2.2.5 F1 줄 · SSE 이름 줄 | 화면 토스트만 — ext `message`(009 OQ-P6)는 아님 |
| 4 토스트 | `spec-002` 토스트 표 `conflict` 행(취소선 → 글자) + 쓰기 원칙 코드 · 500 행 · OQ-66 ⓓ 닫음 · 규칙 22 「화면 글자」 · 머리 개정 ㉟ spec-sync 3 | 판의 `conflict` 는 같은 코드라 바로 시작 · 점유 이동 · 복귀 모두 같은 글자(`board_messages.py` `MESSAGES`) |
| 4 토스트 | `spec-003` 머리 개정 ㉕ spec-sync 3 · `:552` 「`conflict` 글자 미정」 · OQ-A57(`conflict` 몫 닫힘 · 나머지 열린 채) | 앱 `copy.dart` 같은 글자 · 5xx 예상 밖 = 500 글자 |
| 4 토스트 | `spec-001` 머리 ⑱ 줄 · `:475` 케이스 행 · `spec-006` 개정 ⑱ 고침 2 머리 | 「글자 = OQ-W-5」 → 000 §2.2.5 표 |
| 5 고침 6 | `spec-009` 「P3 재시도 키」 | 키 범위 = **병원 + 키** — 같은 키 + 다른 예약 = 409 `idempotency_conflict`(`pen_charts.py:386` `_replay` · 동시도 500 없음) |
| 5 고침 7 | `spec-002` 머리 ㉟ spec-sync 3 ③ | 「방 배정」 이름 원천 = `etc_task_type.title` 먼저 → 과거 작업 이름(`crm_connections.py:270`) — 결함 고침 · 동작 그대로. B1 귀가 500 = 계약 변경 없음(안 적음) |
| 5 고침 11 · fe 3 | `spec-008` U-1 「카드」 줄 · 개정 ③ 머리 끝 | 확정 스레드 카드 배지 = 기존 상태 배지 「확정」(`reservations_request_list.html:23` · 새 글자 없음) · `hospital_seen_at` 비어 있음 = 안 읽음(빨간 점 식) — **개정 ③ 과 맞음**(목록 조건 · 읽으면 빠짐 · 취소됨 · 닫힘 빠짐 · 숫자 · 순서 그대로) |
| 6 status | `spec-009` **draft → stable** · 머리 「확정 · 마감」 줄 · 「이름 제안(구현 전)」 줄 취소선 · `20-spec.md` SPEC List · 펜차트 줄 · OQ 범위 줄 | 선례 SPEC-007(11-24) · 008(11-27) 마감 = dev 머지 뒤 draft → stable. 000 · 001 · 002 · 003 · 008 은 이미 stable 그대로. 모든 머리 줄에 「**prod 대기**」(배포 + 명동점 `--stage pen_chart` = 사용자 지시 때) |
| 7 log | `log.md` 한 행(spec-change, open-resolve · 영향 000 · 001 · 002 · 003 · 008 · 009) · 「최종 수정」 12-02 | |
| frontmatter | 000 · 009 `sources` 첫 줄(`03262824` · 근거 리포트) · 001 · 002 `last_updated` 12-02 | |

## 남긴 OQ (열린 채 · 근거 경로 붙임 — 「2026-12-02 마감(spec-sync 3) — 열린 채」)

| OQ | 근거 |
|---|---|
| 000 OQ-W-6 · W-7 | `code-1-be-report.md` · `redteam-1-report.md` M13 · `code-fix-4-be-report.md` |
| 000 OQ-W-11 | `code-fix-1-be-report.md`(시스템 기기 제한 pending) |
| 000 OQ-W-14 | `research-1-kos-calls.md` §2 |
| 000 OQ-W-15 | `code-fix-1-be-report.md` — **데모 확인됨**(메모만 본문 · 다른 칸 유지) → 닫아도 됨(코디 판단 · 이번엔 열린 채) |
| 000 OQ-W-16 | `delivery-1-report.md`(L4 · L6) |
| 000 OQ-W-17 ~ W-20 | `redteam-2-report.md` W5 ~ W8(dev 확인 필요) |
| 009 OQ-P4 | 코디 몫(연동처 전달 = 사용자 슬랙 완료 · `_RESUME.md` §2) |
| 009 OQ-P6 | ext `message` — 화면 토스트 결정이 닫지 않음(`toast-1-instructions.md`) |
| 009 OQ-P8 | 첫 칸 데모 확인됨 · 나머지 열림(`code-fix-1-be-report.md`) |
| 009 OQ-P10 | DAY-ESC-001 |
| 003 OQ-A57 | `conflict` 만 닫힘 · `task_not_called` · `room_*` · `visit_not_on_board` 열림 |

## 검증

```
python3 scripts/lint-pipeline.py --strict → 0 error, 263 warning · exit 0
products/day 범위: ERROR 0 · WARN 0 (263 은 전부 타 제품)
```

## 계약 준수 · 주의

- 결정 다시 열지 않음 · 화면 글자 새로 짓지 않음(토스트 6줄 = 사용자 표 그대로 · 008 「확정」 = 기존 배지) · 코드 · 머지 · draft 해제 안 함.
- 브리프 §9 머리 「커밋 · push 하지 마라」와 본문 「커밋 · push」가 달라 **본문대로 커밋 · push**(앞 spec-sync 1 · 2 · fix-8 과 같음).
- rebase 로 #977 앞 커밋 sha 가 바뀜(`40ccb38e` → 새 sha 등) — 30-work `Spec Coverage` 의 「#977 `40ccb38e` 미머지」 글(SPEC-009 행)은 Delivery 마감(재결속) 때 코디 · planner Delivery 몫으로 둠(이번에 손대지 않음).
- 「밀려남」 목록은 SPEC-000 에 처음 생긴 자리다(`consultation_overtaken` 은 §2.2.9 「부딪힘」 줄에만 있었음 · `memo_overtaken` 은 SPEC-002 규칙 32 ③) — 검수 W2 의 「목록에 올라 있는지」는 이번에 올림.
