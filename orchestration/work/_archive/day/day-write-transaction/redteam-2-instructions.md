# [reviewer · 최종 레드팀] DAY ↔ KOS 전체 API 최종 점검 — KOS 명세(HAR 147 경로) 대조 · 우리 시스템이 깨지나

너는 **day `reviewer` 워커**다(read-only · 레드팀 · **최종 관문** — 이 점검 뒤 PR 이 올라간다). 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/roles/day/reviewer/role.md`(+ 같은 폴더). **최소한의 정보만 준다** — 다른 사람의 결론 · 고침 보고서는 주지 않는다(앞 레드팀 리포트 하나만 「다시 확인할 목록」으로 준다). 코드를 믿지 말고 깨뜨리려고 읽어라.

## 주는 것 (이것만)
- 코드: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction`(base `origin/dev` `dbd930fb` + 미커밋 변경 = 이번 작업 · `git diff`). `AGENTS.md` 먼저. ⚠ mobile 워커가 `app/` 를 동시에 조금 고치는 중이다(1초 조회) — `app/` 지적은 그 점을 감안.
- **KOS 명세(정답 원천)**: `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/` — `API.md` · `openapi.json`(HAR 107개에서 뽑은 KOS 경로 147개 · 키 · 타입 · 늘 있는 칸 · 상수 · `kos-client-uri`) · `INDEX.md`(경로 → HAR) · 원본 `*.har`. 토큰 · 서명 · 고객 이름은 옮기지 마라.
- 의도: SPEC `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec/products/day/20-spec/`(spec-000 §2.2 정본).
- 다시 확인할 목록: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/redteam-1-report.md`(앞 레드팀 발견 — 고쳐졌다고 들었다 · **믿지 말고 재현 테스트로 다시**).

## 단계
1. **앞 발견 재확인** — redteam-1 의 높음 6 · 중간 14 전부를 재현 테스트로 다시(고쳐짐 / 남음 / 바뀐 꼴로 남음).
2. **KOS 호출 전수 ↔ 명세 대조** — DAY 의 KOS 호출(`backend/day/emr/kos/` 전부 · grep 명령 · 수 남김)마다 코드가 만드는 요청을 `API.md` · `openapi.json` 과 대조: 경로 · 메서드 · 키 이름 · 타입 · 늘 있는 칸 빠짐 · 상수 값 · 날짜 형식 · id 종류(DAY uuid ↔ KOS id) · `kos-client-uri` · 내부/공개. 응답을 읽는 코드가 명세의 응답 꼴과 맞나(없는 칸 기대 · 이름 틀림). 명세에 없는 경로는 「근거 없음」 목록.
3. **DAY API 전수 적대 입력** — 웹 · 앱 `/api` · ext `/api/ext` · 공개 문진: 칸 누락 · 타입 · 다른 병원 / 없는 id · 같은 요청 두 번 · 동시 · 권한 · 토큰 만료 · KOS 4xx · 5xx · 429 · 시간 초과 · 2xx 빈 본문 · id 없음 · 이상한 응답 → 500 · 유실 · 상태 꼬임 · 틀린 성공 · 개인정보 평문.
4. **상태 · 동시성 · migration** — 쓰기 상태 전이 · 잠금 순서(둘 이상 잡는 경로 전수) · 확인 반영 transaction · 저장소 파일 · 동기화가 덮는 값 · 0037 ~ 0039(+ 새것) upgrade / downgrade.
5. **모순** — 코드 ↔ 코드 · 코드 ↔ SPEC · 코드 ↔ KOS 명세.
6. **재현** — 격리 테스트 DB(`scripts/test.sh` · 로컬 compose)에서 `/private/tmp/day-redteam2/` 임시 테스트로. **코드 · 레포 파일 수정 금지 · KOS 실서버 · DAY 서버 · 사용자 포트 · 프로세스 금지.**
7. **리포트** — 맨 위 「PR 올려도 되나」 판정(FAIL = 치명 · 높음 1개라도) · 발견 표(심각도 · 재현 절차 · 근거 파일:줄 · 명세 경로 · SPEC 절 · 재현 여부) · 앞 발견 재확인 표 · KOS 대조 표 · 근거 없음 · 확인 안 됨.

## 리포트
`/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/redteam-2-report.md` 1개.
