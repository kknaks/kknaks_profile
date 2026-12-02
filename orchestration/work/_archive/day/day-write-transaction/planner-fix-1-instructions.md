# [planner] 고침 1 — 검수 1 FAIL(F1 ~ F3) · WARN(W1 ~ W10) · OQ 정리

같은 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` · 같은 SPEC 1 변경 위에서 고친다(커밋 · push · PR 금지 · allowed_paths `products/day/`).

근거: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/review-doc-1-report.md`(지적 · 줄 번호 · 「F3 옛 글 목록」 · OQ 분류 표). 코디 결정 = 아래(사용자 12-01 「나머지는 추천으로」 · 코디 실물 확인). 결정 표 · 원칙 5줄은 다시 열지 마라.

## FAIL

- **F1 → ⓐ** 그 순서 키(방문 등)에 `pending` · `sent` · `unknown` 쓰기 행이 있으면, 그 대상의 **KOS 쓰기를 만드는 조작은 409**(예약 상세 D52 를 현황판 · 모든 화면 쓰기로 일반화 · 오류 코드 이름은 기존 것 재사용 · 화면 글자는 OQ-W-5 로). 규칙 22 「반영 중이어도 막지 않는다」를 이 예외로 고쳐 쓴다(이력). 연결 없는 병원은 행이 없으므로 해당 없음. §2.2.5 한 줄 + 002 규칙 22 · 007 D52 가 같은 문장을 가리키게.
- **F2 → 리포트 고칠 방향 그대로.** `signed_agreement.status` 빼기 · 서명본 id(32 hex)는 P3 때 미리 정해 202 `signedAgreementIds` · 행은 `confirmed` 때 만듦(연결 없는 병원은 바로) · 결과는 P7(`writeId`) · P4 살아 있는 행만 · P5 · P6 아직 없는 id = 404(반영 대기는 P7 로 판정). 009 상태 절 · 케이스 행 맞춤.
- **F3 → 리포트 「F3 옛 글 목록」 줄마다** `~~…~~(→ 2026-12-01 개정 N)` · 표 행은 행째. 빠뜨린 곳이 없게 `kos-retry` · `/retry` · 「KOS 미반영」 · `schedule/open/v1/commands/cancel-reservation` · `get-schedules-by-visitor` · `partner_outbox` · `partner_agreement_` · 「외부를 기다리지 않는다」 를 `products/day/` 전체에서 grep 해 살아 있는 줄을 다 처리하고, 처리한 grep 결과 수를 보고에 적어라.

## WARN

- **W1 → 코디 데모 실물 확인(12-01)으로 닫음:** KOS 일정 `consultation.consultationMemo` = 그 예약의 **첫 번째 상담**(가장 먼저 만든 `consultations[]`)의 `content.text`. 가장 최근 상담을 `change-consultation-information` 으로 고치면 `consultationMemo` 는 안 바뀌고, 첫 상담을 고치면 바뀐다. → ext 상담 메모 대상 = **그 예약의 첫 상담**(만든 시각이 가장 이른 것 · 없으면 `create-consultation` — 그것이 첫 상담이 됨). 「가장 최근 상담」 기본값(OQ-W-12 포함)을 이것으로 바꾸고, 사본은 `consultation`(그 상담 행) + `visit.consultation_info_note` 둘 다 맞춘다(근거 = 이 실물 확인). 2xx 뒤 다시 읽기 = `get-schedule-detail {scheduleId}` 의 `consultation.consultationMemo`.
- **W2 →** 「여러 호출 중 뒤 호출 4xx → KOS 에 들어간 앞 호출은 되돌리지 않는다(보상 없음) · 그 쓰기는 `failed` · DAY 값 반영 안 함 · 기록에 어느 호출까지 갔는지 남김」을 **기본값(사용자 12-01 「추천으로」)** 으로 표시. OQ-W-4 는 닫는다.
- **W3 →** 화면 응답 상태 값을 ext 와 같은 네 값(`pending` · `unknown` · `confirmed` · `failed`)으로 — 「반영 대기」는 `pending`(`sent` 포함). 표면마다 같은 뜻.
- **W4 →** 요청 안(6초)에서 끝난 실패는 **응답만**(SSE 토스트 안 보냄) · 6초 뒤 끝난 것만 SSE.
- **W5 ~ W10 → 리포트 고칠 방향 그대로**(P7 `unsupported` 넣기 · external_ref entity_type 3개 · 기록 이름 `ext_signed_agreement` · `ext_signed_agreement_delete` · 절 순서 · 002 표 머리 글자 고침 · 140 기본값 표시 — F2 로 바뀌면 그에 맞게).

## OQ — 리포트 분류 표대로

- 닫음(기본값): W-1 · W-2 · W-3 · W-8 · W-10 · W-12(→ W1 로 바뀜) · Q41 · P3 · P5(장 수 한도는 기본값 = 사진 올리기와 같은 한도) · P7 · W-4(→ W2) · W-13
- 기본값으로 닫음(사용자 「추천으로」): **W-9** ext 빈 상담 메모 = 메모 비우기(보냄) · **P2** 정기 동기화 없음(백필 수동 재실행) · **P1** DAY 단독 양식 관리 화면 = 이번 범위 밖(남김 — 범위 표시)
- 남김(글자 — 사용자 · 기획): W-5 · P6
- WORK 로 넘김(SPEC 에서 OQ 대신 「WORK 에서 정함」 표시): W-6 · W-7 · Q42
- 확인 작업(남김 · 「구현 전 데모 확인」): W-11 · P8
- Q40 · Q43 · P4 · P9 · P10 · W-14: 리포트 분류대로

## 검증 · 보고

`python3 scripts/lint-pipeline.py --strict` → products/day ERROR 0. 보고 파일 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/planner-fix-1-report.md`(지적별 고친 파일:줄 · F3 grep 결과 수 · 닫은 OQ 표). 완료 보고는 브리프 §9 두 채널 그대로.
