# planner-fix-1 결과 보고 — 검수 1 FAIL F1 ~ F3 · WARN W1 ~ W10 · OQ 정리

- 작업: day `planner` · task `task_8b436401a2b2` · dispatch `ctx_7d8ce3ee80a0` · 2026-12-01
- 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` (커밋 · push · PR 안 함)
- 근거: `review-doc-1-report.md` · 코디 결정(브리프 — 사용자 「나머지는 추천으로」 · 코디 데모 실물 확인)

## 상태: done

## 수행 내용 — 지적별

| # | 고친 곳 | 내용 |
|---|---|---|
| F1 | `spec-000` §2.2.5 새 줄 「반영 대기 중 다음 조작」 · §2.2.8 현황판 행 · `spec-002` 규칙 22(머리 취소선 + 새 문장) · 개정 ㉟ 고침 1 · `spec-007` 케이스 행 「쓰기 결과 전 같은 버튼」 · 고침 11 보충 · Rule 13 · `spec-008` ext 검사 순서 · OpenAPI 행 · `spec-009` P3 검사 8 · P6 · 케이스 행 · `spec-003` 개정 ㉕ ① | ⓐ 같은 순서 키에 `pending` · `sent` · `unknown` 행이 있으면 KOS 쓰기를 만드는 조작 = 409 `conflict`(기존 코드 재사용) · DAY 전용 조작 · 읽기는 안 막음 · 연결 없는 병원 해당 없음 · 화면 글자 = OQ-W-5. 002 규칙 22 · 007 D52 · 008 · 009 가 000 §2.2.5 를 가리킴 |
| F2 | `spec-000` `signed_agreement` 표(`status` 행 삭제 · 머리말 · `id` 칸) · `spec-009` 흐름 그림 · 흐름 4 · 5 · P3 · P4 · P5 · P7 · P3 검사 표 · P6 · 케이스 표 · 「상태 / Lifecycle」 절 · 고침 1 머리말 | 상태 칸 없앰 · 서명본 id 를 P3 때 정해 202 `signedAgreementIds` · 행은 `confirmed` 때(연결 없는 병원은 바로) · 결과 = P7 · P4 살아 있는 행만 · P5 · P6 아직 없는 id = 404 |
| F3 | 아래 「F3 grep」 | 리포트 「F3 옛 글 목록」 줄 전부 + grep 으로 찾은 살아 있는 줄 처리 · 표 행은 행째 취소선 |
| W1 | `spec-000` §2.2.6 상담 메모 행 · `spec-008` 상담 메모 경로 행 · OQ-W-12 | 대상 = 그 예약 **첫 상담**(만든 시각 가장 이른 것 · 없으면 create = 첫 상담) · 다시 읽기 = `get-schedule-detail {scheduleId}` `consultation.consultationMemo` · 사본 = `consultation` + `visit.consultation_info_note` · 근거 = 코디 데모 실물 확인 |
| W2 | `spec-000` §2.2.3 「한 건이 여러 KOS 호출」 · OQ-W-4 · `spec-007` 고침 11 보충 | 기본값(사용자 「추천으로」) 표시 — 보상 없음 · `failed` · DAY 반영 안 함 · 어느 호출까지 갔는지 기록 · OQ-W-4 닫음 |
| W3 | `spec-000` §2.2.3 「쓰기 결과」 · §2.2.5 화면 행 · `spec-003` 개정 ㉕ ① · `spec-008` 고침 1 ② | 화면 · 앱 · ext 결과 = `pending`(`sent` 포함) · `unknown` · `confirmed` · `failed` 네 값 같은 뜻 |
| W4 | `spec-000` §2.2.5 화면 행 · `spec-002` 규칙 22 실패 토스트 · `spec-003` ㉕ ① · `spec-007` 고침 11 보충 | 요청 안(6초) 실패 = 응답만 · 6초 뒤 끝난 것만 SSE |
| W5 | `spec-009` P7 · `spec-008` 상태 조회 행 | `error.code` 에 `unsupported` |
| W6 | `spec-000` §3 02 `external_ref` 「`entity_type` 값 추가」 | `agreement_category` · `agreement_template` · `signed_agreement` |
| W7 | `spec-009` P3 검사 9 · P6 | 기록 이름 `ext_signed_agreement` · `ext_signed_agreement_delete` |
| W8 | `spec-000` | §2.2.7 → §2.2.8 순서 |
| W9 | `spec-002` 「KOS 쓰기 — 동작별」 표 머리 · 개정 ㉟ ② | 「확인(2xx 뒤 바로 다시 읽기 …)」로 머리 글자 고침 |
| W10 | `spec-009` P6 | F2 로 바뀜 — 반영 대기 409 = F1 적용 · 「기본값(planner 제안 · 코디 F1 결정의 적용)」 표시 |

## F3 grep (`products/day/` · `90-archive` 뺌 · 패턴 8개)

| 패턴 | 처음 나온 수(고치기 전) |
|---|---|
| `kos-retry` | 14 |
| `/retry` | 9 |
| 「KOS 미반영」 | 45 |
| `schedule/open/v1/commands/cancel-reservation` | 4 |
| `get-schedules-by-visitor` | 4 |
| `partner_outbox` | 20 |
| `partner_agreement_` | 5 |
| 「외부를 기다리지 않는다」 | 7 |
| **합계** | **108** |

- 그중 취소선 밖 · 「2026-12-01」 표시 없는 **살아 있는 줄 = 66** → 고침 뒤 **22**(21 줄).
- 남긴 22 는 모두 의도: ① 새 원칙 본문이 「없앤다」로 이름을 부름(000 `:246 · :258 · :299 · :1573` · 009 `:43 · :219`) ② 지난 개정 머리말 · 「달라진 곳」 기록 표(000 `:66` · 002 `:78 · :1475 · :1490 · :1600`(닫은 OQ-94 행)) ③ `log.md` 이력(`:98 · :100 · :101`) ④ 008 「기존 ext 쓰기」 표의 「지금」 칸(`:781 ~ :783 · :787`) ⑤ 002 규칙 31 `:1351` 「DB transaction 안에서 외부를 기다리지 않는다」 = 지금도 맞는 규칙(DB transaction 은 KOS 동안 열지 않음 — 000 §2.2.5) ⑥ 002 `:1370` 옛 규칙 39(이미 통째 취소선 · 안쪽 취소선 짝 때문에 스캔에 걸림).
- 패턴 밖이지만 같은 계약: 「[다시 시도]」 — 007(시나리오 · 케이스 5행 · Rule 13 · 반영 표 · OQ-D01) · 008(버튼 줄 · 화면 표 · 상태 표 · 경로 3행 · 실패 처리 · 케이스) 도 처리.
- 지금 수는 취소선 뒤 표시 글이 같은 낱말을 다시 써서 늘었다(셈은 처음 수 기준).

## 닫은 OQ

| OQ | 처리 |
|---|---|
| W-1 · W-2 · W-3 · W-8 · W-10 | 닫음(기본값) — 000 §6 표 |
| W-12 | 닫음 — W1(첫 상담 · 실물) |
| W-4 | 닫음 — W2 기본값 |
| W-9 | 닫음(사용자 「추천으로」) — ext 빈 메모 = 비우기로 보냄. ※ 내 OQ-W-9 는 원래 「빈 오더 메모」였고 브리프는 「ext 빈 상담 메모」라 적음 → ext 빈 메모(상담 · 오더) 둘 다 보냄 · 화면 오더 메모 빈 글은 지금 그대로로 적음 |
| W-13 | 닫음(결정) |
| Q41 | 닫음(기본값 — 그대로) |
| P2 | 닫음 — 정기 동기화 없음 · 백필 수동 재실행 |
| P1 | 기본값으로 닫음 — 이번 범위 밖(범위 표) |
| P3 · P5(장 수 = 사진과 같음) · P7 · P9 | 닫음 |
| 남김(글자) | W-5 · P6 |
| WORK 에서 정함 | W-6 · W-7 · Q42 |
| 구현 전 데모 확인 | W-11 · P8 |
| 코디 몫 · 참조 | Q40 · Q43 · P4(코디) · P10(ESC-001) · W-14(사실 — 참고) |

## 검증

```
python3 scripts/lint-pipeline.py --strict → 0 error, 263 warning · exit 0
products/day/ 범위: ERROR 0 · WARN 0 (263 은 전부 타 제품 — 무관)
```

## 미결 · 주의점

- F1 오류 코드 = 기존 `conflict`(현황판 복귀 · 001 매트릭스) 재사용 — D52 는 서버 코드가 없던 화면 잠금이라 이 코드로 새로 막는다.
- 008 예약 요청 스레드: [다시 시도]를 없앴고 실패 뒤 길 = [접음](실패 접기) → 버튼 다시 누름. [접음] 은 그대로 둠(새 정책 아님).
- `config/projects/day.json` `data_rules` 의 옛 쓰기 문장은 코디 몫(리포트 참고 그대로).
