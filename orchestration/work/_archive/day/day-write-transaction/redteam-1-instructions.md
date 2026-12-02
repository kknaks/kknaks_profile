# [reviewer · red team] DAY ↔ KOS 전체 API 점검 — 값이 맞나 · 우리 시스템이 깨지나

너는 **day `reviewer` 워커**다(read-only · 레드팀). 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/roles/day/reviewer/role.md`(+ 같은 폴더). **일부러 최소한의 정보만 준다** — 다른 사람의 결론 · 보고서는 주지 않는다. 코드를 믿지 말고 깨뜨리려고 읽어라.

## 주는 것 (이것만)
- 코드: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction`(base `origin/dev` `dbd930fb` + 미커밋 변경 = 이번 작업 · `git diff` 로 범위를 보라). `AGENTS.md` 먼저.
- KOS 실물(정답 원천): `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/reference/` 아래 `*.har`(특히 `2026-12-01-pen-chart/` · 그 밖 날짜 폴더의 HAR 도 KOS 실물이다) — 경로 · 본문 키 · 응답 모양만 써라(토큰 · 서명 값 · 고객 이름 옮기지 마라).
- 의도: SPEC `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec/products/day/20-spec/`(spec-000 §2.2 가 쓰기 원칙 정본).

## 단계
1. **API 전수 표** — DAY 엔드포인트 전부(웹 라우터 · 앱 `/api` · ext `/api/ext` · 공개 문진)와 KOS 호출 전부(`backend/day/emr/kos/`)를 grep 으로 센다(쓴 명령 · 수를 남겨라).
2. **KOS 로 가는 값 대조** — KOS 쓰기마다 코드가 실제로 만드는 본문을 HAR 실물과 대조: 키 이름 · 타입 · 필수 · 날짜(UTC `Z` · 초 자릿수) · id 종류(DAY uuid ↔ KOS id 혼동) · enum · null / 빈 글자 · 통째로 보내야 하는 본문(예약 변경 · 상담 수정 = 칸 전체) · 헤더(UA · `kos-client-uri` · 토큰 종류 · 공개 vs 내부). HAR 에 없는 호출은 「근거 없음」.
3. **적대 입력** — API 마다: 칸 누락 · 잘못된 타입 · 다른 병원 / 없는 id · 같은 요청 두 번 · 동시 요청 · 권한 없는 직원 · 토큰 만료 · KOS 4xx · 5xx · 시간 초과 · 2xx 인데 본문 빔 / id 없음 · 기대와 다른 응답 모양. 코드 경로를 끝까지 따라가 **500 · 데이터 유실 · 상태 꼬임 · 사용자에게 틀린 성공**을 찾는다.
4. **상태 · 동시성** — 쓰기 상태 전이 · 잠금 순서(둘 이상 잡는 경로) · 롤백 · 저장소 파일 · 동기화가 덮는 값 · migration upgrade / downgrade.
5. **모순** — 코드 ↔ 코드 · 코드 ↔ SPEC · 코드 ↔ HAR 가 다른 말을 하는 곳.
6. **재현** — 할 수 있는 것은 격리 테스트 DB(`scripts/test.sh` · 로컬 compose)에서 `/private/tmp/day-redteam/` 임시 테스트 · 스크립트로 실제로 재현. **코드 · 레포 파일 수정 금지 · KOS 실서버 · DAY 서버 · 사용자 포트 · 프로세스 금지.**
7. **리포트** — 발견마다 심각도(치명 · 높음 · 중간 · 낮음) · 재현 절차 · 근거(파일:줄 · HAR 파일+항목 · SPEC 절) · 재현 여부(재현됨 / 코드 추적). 확인 못 한 것은 「확인 안 됨」 따로.

## 리포트
`/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/redteam-1-report.md` 1개(맨 위 요약 10줄 · API 전수 표 · 발견 표 · 확인 안 됨).
