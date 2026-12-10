
# 재개 노트 — day-chatting (day)

**지금**: 문진 /q 시안 **최종 확정**(12-09 사용자 「시안 끝났다」) — 정본 = reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/ · 결정 기록 = design-feedback.md F1~F47. 미커밋
**다음**: 이 작업 범위 = **시안만**(사용자 12-09 「시안만 하라니까」). 스펙 · 코드 제안 금지. 남은 것 = 채팅 웹 시안(사용자 지시 때)

세팅: `scripts/new-work.sh day day-chatting` · 설정 SSOT `config/projects/day.json`
코디handle: `term_5d91dc83-f96b-46d1-a61a-2e957823e7f2`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리



## 1. 지금

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [x] researcher 조사 완료 → research.md (12-09)
- [x] designer — 문진 /q 시안 v1 (12-09)
- [x] designer — 문진 시안 v2 (12-09)
- [!] HAR 모음엔 양식 읽기 응답 없음(설문내용.har = submit-questionnaire/legacy 제출 요청 · 설문전송.har = 링크 발급). v2 원천 = KOS DEMO get-visitor-questionnaire
- [x] (지난) 시안 문항 = 설문내용.har 제출본 → 고른 선택지만 있음(단일 질문이 선택지 1개). 양식 전체 원천 필요
- [ ] 이메일: KOS 고객 정보엔 이메일 칸 있음(사용자 화면 12-09) · 문진 제출 API(submit-visitor-questionnaire)에만 없음 → KOS 고객 정보 수정 호출로 넣을지 스펙 때 정함
- [ ] 6MiB 앞단 상한(Caddy) — 앱 동영상 >6MB 막힘 여부 운영 확인 안 됨. 처리 범위 미정
- [!] 시안 · 스펙 발주는 사용자 승인 뒤

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-09 | 작업 범위 = ① 채팅을 앱 + 웹에서 ② 문진 QR 필수값 · 디자인 개편. 시안 · 스펙 전에 조사 먼저 | 사용자 지시 |
| 2026-12-09 | 문진 필수 = 이름 · 생년월일 · 성별 · 이메일. 페이지 자체를 다시 디자인(가독성) · 시안 먼저 | 사용자 |
| 2026-12-09 | 문진 선택 칸(국가번호+휴대폰 · 주소 · 상세주소)은 남김 | 코디 기본값 — 시안 보고 때 사용자 확인 |
| 2026-12-09 | 시안 = DAY 디자인 시스템 그대로 · 없는 작은 부품은 기존 토큰으로 만든다 | 사용자 |
| 2026-12-09 | 문진 쪽 = 시작 · 기본 · 시술 정보(시술+예산) · 건강 · 추가 정보+동의 · 끝 / 질문 1열 · 보충 칸 오른쪽 한 부품 / 필수 = 기본 4 + 건강 8 + 사용 가능한 언어 | 사용자 F17~F20 |
| 2026-12-09 | 문진 시안 최종 = questionnaire-v2/ 현재 파일(코디 직접 수정 F33~F47 포함) · 구성 = 시작(인사 · 언어 · 동의) → 기본 → 시술 정보(+언어 · 통역) → 건강[제출] → 끝 | 사용자 「시안 끝났다」 |
| 2026-12-09 | 이번 작업은 시안만 — 스펙 · 구현은 하지 않는다 | 사용자 |
| 2026-12-09 | 웹 채팅에 브라우저 알림 넣음(SPEC-005 「웹 알림 제외」 문장 바뀜) | 사용자 |
| 2026-12-09 | 웹 디자인 정본 = reference/2026-12-03-day-design 기준판 | 사용자 확인 |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| researcher | `term_79f31fb7-7387-439e-896a-699cc9ab8851` | `task_3e2f173ffac9` | `ctx_51d26a61b6ef` | `day-chatting-research-brief.md` | 완료 · 검토 끝 (run_e871e2fc6e97) |
| designer | `term_2e86fc19-af77-47a6-bf89-4a557d2cf94a` | `task_cf1c02dd6425` | `ctx_040fd91e8a9c` | `day-chatting-design-brief.md` | v1 완료 |
| designer | `term_2e86fc19-af77-47a6-bf89-4a557d2cf94a` | `task_9d34151d7a3f` | `ctx_dee0aaeebd3c` | `design-2-brief.md` | v2 완료 |
| designer | `term_2e86fc19-af77-47a6-bf89-4a557d2cf94a` | `task_95c144f83684` | `ctx_b90e44b2ab82` | `design-3-brief.md` | v3 완료 |
| designer | `term_2e86fc19-af77-47a6-bf89-4a557d2cf94a` | `task_076168b159d5` | `ctx_81bdb443292e` | `design-4-brief.md` | v4 완료 |

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- spec PR: <링크>
- code PR: <링크>
- 리포트: `<review-*-report.md>` · `<research-*.md>`
- 커밋: `<sha>` — <한 줄>

## 5. 이력 (최신이 위)

- `<YYYY-MM-DD>` <무슨 일이 있었나 — 한 줄>

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
