# [backend] code 고침 2 — 코드 검수 1 FAIL F1 ~ F7 · WARN W1 ~ W17

같은 워크트리 · 같은 규칙(`code-1-instructions.md` · 네 브리프 §5 · §8 · §9). 고침 1(미결 · 데모) 위에서 이어서.
근거: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/review-code-1-report.md` — **표의 「고칠 방향」 그대로** + 코디 결정:

- **F1 ~ F7 전부 고친다**(리포트 방향 그대로). F7 = DAY 에 없는 지난 방문만 `get-schedule-detail` 보충 · 외부 응답에 없는 값을 추정해 채우지 않는다(없으면 비움).
- **W1 ~ W12 · W14 · W15 · W17 고친다**(리포트 방향 그대로). 특히:
  - **W2 테스트 약화** — 지운 오류 코드 단언을 되살리고 코드가 `conflict` 를 내게(방문 잠금 직후 `has_open`). 테스트를 약화해 통과시키지 마라.
  - **W3 · W6 잠금 순서** — 순서 키 잠금 → 방문 잠금 한 순서로 통일(확인 · 동기화 · 현황판 · 사진 · 여권 · 메모 · 수납 · ext). 교착 가능 경로를 테스트 또는 근거로 닫아라.
  - **W7 · W8** — 확인 반영을 상태 전이와 같은 transaction 에서.
  - **W9** — 2xx 인데 새 id 없음 = `unknown`.
  - **W15 OpenAPI** — 쓰기 경로 `X-Ext-Staff-Id` `required: true` · `format: uuid` · 400/404/409 오류 본문 스키마 · P3 multipart 스키마 — SPEC 008 · 009 OpenAPI 글 표 그대로. 생성 OpenAPI 를 직접 열어 확인하고 `scripts.devtools.contracts --write` 재생성.
  - **W17** — 0038 upgrade 첫머리 가드(반영 대기 `partner_outbox` · 수납 `queued/registering` 있으면 중단 · offline 은 건너뜀).
- **W13 → A6 과 같게 범위 밖**: 연결 없는 병원의 데스크 수납은 지금 그대로 두고 report 에 「DAY 단독 운영 별도 SPEC」으로.
- **W16 → 코드로 맞춘다**: 본문 검증을 서비스의 검사 순서 ⑤ 자리로(② ~ ④ 뒤). 어렵다면 멈추고 `[질문]`.

검증: 바꾼 테스트만 + 마지막 전체 한 번(`scripts/test.sh backend/tests` · 실패 0). verify-day-chart 가 묶은 함수가 또 바뀌면 고침 1 과 같은 절차로 다시(약화 금지 · 못 돌리면 blocked). 보고 `work/day-write-transaction/code-fix-2-be-report.md`(지적별 고친 파일:줄 · 테스트). 완료 보고 두 채널(subject 「backend 완료: code 고침 2」).
