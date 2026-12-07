# [backend] 2차 — 코드 검수 FAIL 1 · WARN 고침

같은 워크트리 · 같은 규칙(allowed_paths 는 1차 그대로 + 1차에서 승인한 `scripts/deploy/vm-deploy.sh`). 검수 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-1-report.md`.

- **F1 = (a)**: 기존 `check-promotion` 은 `origin/dev` 그대로 되돌리고(migrate-prod 가 부름 — 사용자 결정 「migrate-prod 이번엔 안 바꿈」), deploy-prod 전용 명령(예: `check-stg-promotion` 또는 기준 브랜치 인자)을 새로 두고 `deploy-prod.yaml` 만 그것을 부른다. `test_deploy_promotion.py` 를 두 기준으로 나눠라. `migrate-prod.yaml` 은 여전히 손대지 마라. 문서(`docs/development/deployment.md` :45 · :150 · :235 근처)가 코드 사실과 맞는지 다시 확인.
- **W1**: X19 시험을 카드 방 「방 배정」이 **없는** 상태로 — `gather(home, auto_round)` 결과가 「(home 200 ∧ add-flow-tasks 0건) 또는 (add 1건 ∧ home 409 conflict)」만이고 둘 다 생기지 않음을 단언.
- **W2**: ⑦ 업체 미지원이면 병원마다 한 번 info(`_tell_unsupported` 관례) · 회차 요약에 hold 실패 · 건너뜀 칸.
- **W3**: 코드 변경 없음. 배포 identity 는 앱 등록 하나(OIDC subject environment dev · prod 둘 · AcrPush — 코디 확인 `~/.config/day/infra.json`). `docs/development/deployment.md` 준비 표 「ACR 권한」 줄을 「배포 identity(dev · prod 같은 앱) = AcrPush」로 사실대로.
- **W4**: 코드 그대로(e2e 확인 거리).

검증: 고친 시험 파일 · deploy 시험만 · ruff · shellcheck · actionlint. 전체 check.sh 금지. 커밋 금지.
완료 보고는 dispatch preamble 의 worker_done 방식(두 명령 · 코디handle `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`).
