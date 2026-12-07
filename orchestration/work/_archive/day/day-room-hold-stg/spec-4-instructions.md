# [planner] 4차 — 배포 문서를 구현 사실에 맞춤

같은 워크트리 · 같은 규칙. 이미 커밋 `bb731bc2`(PR mediness#979) 위에 **미커밋 변경으로** 남겨라(커밋 · push 는 코디).

구현(CENTURION_DAY PR #329 · `9d06f8f6`) 사실과 다른 곳을 `products/day/40-architecture/deployment.md`(필요하면 README 요약 · log.md) 에서 고친다:
- stg push = **검사만**(`stg-gate.yaml` · Azure · 이미지 없음). 이유 = 배포 OIDC federated credential 이 environment dev · prod 뿐.
- **이미지는 prod push 때** `prepare-image`(있으면 재사용 · 없으면 빌드). prod 증거 = `check-stg-promotion`(ff ∧ origin/stg 조상) + 그 SHA 의 stg-gate 성공 실행(GitHub API).
- VM `vm-deploy.sh` deploy prod 의 dev 배포 이력 검사 제거.
- migrate-prod = **이번엔 안 바꿈**(`check-promotion` = origin/dev · dev 이력 · dev DB head 그대로) — 사용자 2026-12-05 「db 변경이 생길때 하자 · migration 있으면 dev 부터」. 미결 표의 기본값 · 코디 추천 문장은 이 결정으로 닫아라.
- 「stg 가 만든 이미지」 · 「stg 이미지」 같은 문장 전수 grep 해서 전부 맞춤(products/day 전체).

lint `--strict` products/day ERROR 0 · WARN 0. 완료 보고는 preamble 의 worker_done 방식(두 명령 · 코디handle `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`).
