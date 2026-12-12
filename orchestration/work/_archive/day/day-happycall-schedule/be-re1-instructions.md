# be-re1 — 백엔드: 확정본 중복 제거 · 0052 · 구분 6

읽을 것: `contract-re1.md`(최종 결정) → `schema-min-1-report.md` §0~§6 · 부록 grep(고칠 곳 전수).
코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule` · 브랜치 `kknaksss/day-happycall-schedule-re1`(origin/dev 50d6f0f1).

## 범위
- 보고서 §4 「코드」 표의 backend 파일 전부 + §6-3 backend 파일 + 0052(§3 + 계약 D6 데이터 이관) + §4 · §6-4 시험 전부. 목록 밖에서 깨지면 그것도 — **`schedule_version`·`kind`·`confirm`·`schedule_convert`·`welfare_` 를 다시 grep 해서 0 이 될 때까지**(시험 · 문서 주석 포함, migration 0050 본문은 그대로).
- frontend(`backend/day/js/*` · `static/day.js` · 템플릿)는 frontend 워커 몫 — 단 `templates/work_settings.html` categories 두 값은 백엔드 시험과 묶이니 frontend 와 겹치지 않게 **손대지 말고** 보고에 적기.
- 에러 코드 추가 없음(필요하면 기존 것). 오류 코드/스키마가 바뀌면 taut · formal verification source-map 재동기화(전에 쓴 절차 — be-fix-13 보고 참고).

## 시험
- 관련 시험만 직렬(`-p no:xdist` 또는 workers 1). 전체 check.sh 는 코디가 돌린다. 병렬 시험 금지.
- 로컬 스택(포트 11440)은 코디 것 — 띄우거나 끄지 않는다. DB 는 시험용만.

## 산출
- `be-re1-report.md`(이 폴더): 바꾼 파일 · 0052 요약(두 경로 시험 결과) · grep 0 확인 · 시험 결과 · frontend 에 넘길 API 실제 꼴.
- commit/push/PR 금지. 비밀값 출력 금지. 한국어.
