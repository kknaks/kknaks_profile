# planner SPEC 1 — 완료 보고(worker_done 본문 옮김 · 2026-12-01)

task `task_d2253b1b5612` · dispatch `ctx_07dfd9b3c890` · spec 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec`(base `ae8effbc` · 미커밋)

변경 파일(13, 커밋 안 함): 10-decision.md(현재 결론에 원칙 5줄 + 뒤집은 앞 결정 목록 · 새 ESC 없음 · 서명본은 ESC-001 참조만) · SPEC-000 개정 ⑦(정본 새 §2.2 — 2.2.0 연결 있는/없는 병원 두 갈래 · 원칙 ①~⑤ · 계정 표 · 상태 전이(unknown 새 값 · 재전송/[다시 시도] 없앰) · 큐 행 모양(order_key·kind·confirm·error_kind) · 화면 6초 대기→unknown→SSE / ext 202+GET /writes/{writeId} · 2xx 뒤 다시 읽기 표 · 범위 밖 · 2.2.8 케이스 매트릭스(쓰기×{2xx맞음·2xx안맞음·4xx·5xx·시간초과·토큰없음}) · external_outbox 칸 · 펜차트 표 셋(KOS id는 external_ref에만) · 저장소 agreement · partner_outbox·캐시 2표 없앰 · OQ-W-1~14) · 001 개정 ⑱(규칙 4를 원칙 ①로 · 자동 조작 시스템 유지 · S-4 3/OQ-5 뒤집음 · staff_login_required) · 002 개정 ㉟(규칙 21·22·24·39 · L-1~L-6·L-12 원천 10초→1~6초 · L-10 칸 보호 없앰 · 사진 = 큐) · 003 개정 ㉕(앱 writeStatus · 사진 KOS 미반영/[다시 시도] · 여권 [사진 다시 올리기] 없앰) · 006 개정 ⑱(공지→큐 · 5xx=unknown) · 007 고침 11(D53 일반화 · 취소 = 내부 schedule/reservation/v1/commands/cancel-reservation · retry 경로 없앰 · 여권→큐) · 008 개정 ②(POST /reservations 제거 · X-Ext-Staff-Id 필수 uuid · 3종 큐 · 상담 메모 = 가장 최근 상담 change-consultation-information/없으면 create · 방문 이력 = get-schedule-summaries + _history_rows 칸 대조표(없는 칸은 get-schedule-detail 보충) · OpenAPI 글 표 · OQ-Q40~43) · 새 spec-009-pen-chart.md(draft · DAY-DOC-13 · 원장 = DAY · ext P1~P7 · KOS 등록/삭제 · 백필 펜차트 템플릿 단계 · OpenAPI · 케이스 매트릭스 · OQ-P1~P10) · 20-spec.md · 30-work.md(Spec Coverage 행 — lint 동기 필수라 한 줄만, WORK 없음) · log.md · 40-architecture/system.md 가리킴.

검증: python3 scripts/lint-pipeline.py --strict → 0 error · 263 warning(전부 타 제품 — products/day 경고 0) · exit 0. (코디 재실행 확인 0 error)

계약 준수: 원칙 5줄·결정 표 다시 열지 않음 · KOS 경로/칸은 HAR(응답 키 확인: get-schedule-summaries · get-consultations-by-visitor-id · cancel-reservation {eventId} · delete-visitor-images {})·research 것만 · 새 공개 경로 없음 · 화면 문구 비움(OQ-W-5) · 코디 추가 지시(KOS 없는 병원 갈래 · 펜차트 원장 DAY · ext 응답 연결 무관) 반영.

미결·주의:
① 기본값으로 둔 것 — 2xx 뒤 6초 안 안 맞음 = unknown(OQ-W-1) · unknown 마무리 상한 180초(W-2) · unknown 동안 같은 키 뒤 행 대기(W-3) · 가장 최근 상담 기준 칸(W-12)
② 만들기 쓰기 unknown 시 KOS id 못 찾는 위험(W-7) · 여러 호출 중간 4xx면 KOS 앞 호출은 되돌리지 않음(W-4)
③ 브리프의 서명본 'KOS 이미지 id' 칸은 추가 지시(data_rules)대로 external_ref로 옮김 · signed_agreement.status 는 쓰기 결과 사본(업체 칸 아님)이라 둠 — 검수 판단 필요
④ 펜차트 ext 응답 id가 KOS id→DAY uuid로 바뀌어 차티 계약 변경(OQ-P4)
⑤ 문진 공개 3경로·[다시 보내기]는 예외로 그대로(OQ-W-13)
