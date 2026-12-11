---
type: concept
id: artifact-promotion
title: 산출물 승격 — 한 번 빌드해 dev 에서 확인한 것을 prod 로 (Artifact promotion · Build once, deploy many)
aliases:
  - 빌드 한 번 배포 여러 번
  - build once deploy many
  - prod fast-forward 배포
  - 같은 SHA 이미지
  - Play 트랙
  - 버전 승격
  - internal
  - alpha
  - closed testing
  - stg 관문
  - 검사 한 번
up:
  - 2026-11-12-prod-deploy-re1
  - 2026-11-16-android-app
  - 2026-12-07-day-room-hold-stg
tags:
  - 인프라
  - 배포
  - ci-cd
---

# 산출물 승격

**prod 에서 새로 빌드하지 않는다.** dev 에서 빌드 · 배포 · 확인한 커밋의 이미지를 그대로 prod 로 올린다. prod 에 가는 것은 「무엇을 올렸나」 라는 커밋 하나다.

## 정의

- dev 브랜치 머지 → 이미지를 커밋 SHA 로 한 번 빌드 → dev 배포 · 확인.
- prod 브랜치를 **그 커밋으로 fast-forward** 만 한다(merge · squash 금지 — 새 커밋이 생기면 새 SHA 라 확인한 이미지와 다르다).
- prod 배포는 그 SHA 의 이미지를 받아 띄운다. DB migration 은 확인 문자열이 있는 수동 단계로 따로 돌린다.

## 왜 중요한가

prod 에서 다시 빌드하면 「dev 에서 본 것」과 「prod 에 올라간 것」이 같다는 보장이 사라진다(의존성 · 빌드 시점 차이). SHA 하나로 묶으면 롤백도 「이전 SHA 로 다시 올리기」가 된다 → [[ci-cd]]

DAY 첫 prod 배포에서 `prod` 브랜치는 있었지만 워크플로 파일이 없어, 첫 fast-forward push 의 배포가 `revision-mismatch current=none`(DB 가 비어 있음)으로 멈추는 것이 **정상 경로**였다 → migration 수동 실행 → 같은 배포 실행을 다시 돌림.

## 경계와 오해

- **환경 설정은 이미지 밖이다** — 같은 이미지가 env · 비밀로 dev / prod 가 된다 → [[externalized-configuration]] · [[secret-store]]
- **migration 은 승격 대상이 아니다** — 이미지와 달리 되돌리기 어려워 사람이 확인하고 돌린다.
- **멈춤이 실패가 아닐 수 있다** — 순서가 정해진 첫 배포는 일부러 멈추는 단계를 끼고 있다. 사유 코드로 정상 멈춤인지 가른다.

## 함께 보는 개념

- [[zero-downtime-deployment]] — 올리는 방식
- [[web-application-deployment]]

### dev 이미지 그대로 prod — 핫픽스도 dev 배포를 기다린다 (DAY 2026-11-25)

- prod 배포는 dev 배포가 만든 같은 SHA 이미지(ACR)를 쓰고, migrate-prod 는 dev DB 가 그 이미지 head 인지 먼저 본다 → dev 배포 끝나기 전엔 prod 시작 불가. 순서 = dev 머지 → dev 배포 → migrate-prod(`--ref prod`) → `git push <sha>:prod`(ff) → prod 배포.
- 스쿼시 머지는 새 SHA 라 PR 검사 통과를 못 쓰고 dev · prod 워크플로가 검사를 각각 다시 돈다(각 ~10분). 출처: [[2026-11-25-day-kos-call-notify]]

- **핫픽스도 dev 이력을 건너뛰지 못한다** — deploy-prod 는 fast-forward 이면서 dev 배포 성공 이력의 SHA 만 받는다. prod 위에 핫픽스만 얹는 건 불가능하고, dev 에 그 사이 들어간 판이 같이 간다. dev 가 그 뒤 더 나아가면(남의 migration 포함) 승격 대상을 dev 머리가 아니라 **우리 SHA 로 고정**한다. prod checks 가 시간 의존 시험으로 흔들리면 같은 run 의 실패 job 만 재실행한다(`gh run rerun --failed`) — prod 는 그동안 옛 판 그대로. 출처: [[para/projects/company/day/log/2026-12-02-day-accept-autostart|day-accept-autostart 회고]]

### stg 를 사이에 — 검사는 stg push 에서 한 번, prod 는 그 성공을 확인만 (DAY 2026-12-05 ~ 07)

- dev 에서 바로 prod 로 올리면 dev 에 섞인 **미완 작업까지 배포 범위**에 딸려 간다. 브랜치를 prod · stg · dev 로 나눴다(stg = 서버 없는 브랜치). 평소 dev → stg(일반 머지 · 스쿼시 금지 — dev 가 stg 커밋을 조상으로 가져야 다음이 깔끔) → prod(ff). 핫픽스 = stg 에서 → prod + stg → dev 머지.
- **전체 검사 = stg push 관문 한 번**(`stg-gate.yaml` · 긴급 `skip_checks`). 로컬 check.sh · PR 검사는 선택. prod push 는 ① stg 조상 + ff ② 그 SHA 의 stg 관문 성공 실행을 GitHub API 로 확인만 하고 이미지를 준비해(`prepare-image` — 재사용/빌드) 배포. 첫 실행: 관문 22분 · prod 3분.
- **클라우드 자격 증명이 환경을 묶는다** — Azure OIDC federated credential 이 environment dev · prod 뿐이라 stg 관문에서 이미지를 못 만든다 → 이미지는 prod push 때. 「stg 가 이미지를 만든다」는 credential 을 늘릴 수 있을 때.
- **조건 하나를 바꾸면 그걸 쓰는 다른 문도 바뀐다** — `check-promotion` 을 stg 로 바꿨더니 migrate-prod 관문까지 조용히 바뀌었다(검수 F1). 기존 명령은 두고 stg 전용 명령을 새로. stg 머지 commit 은 dev 에 배포된 적이 없어 「dev 배포 이력」 검사(`require_dev_history`)도 prod 에선 뺐다. migration 있는 변경은 dev 부터(관문 정리는 DB 변경이 처음 생길 때).
- 출처: [[para/projects/company/day/log/2026-12-07-day-room-hold-stg|day-room-hold-stg 회고]] §2

### 확인 단계는 prod 절차에만 있다 — 처음 보는 출력 꼴에서 멈춘다 (DAY 2026-12-11)

- dev 배포는 migration 을 확인 없이 돌리고, migrate-prod · deploy-prod 는 「DB 리비전 = 이미지 head」를 **`alembic current` 출력을 정규식으로 읽어** 확인한다. 두 갈래를 합친 merge 리비전(0049)에서 출력이 `0049_… (head) (mergepoint)` 가 되자 정규식이 못 읽어 `current=none` → 「dev 는 되는데 prod 만 안 된다」. 같은 코드, 다른 절차.
- **관문 스크립트는 prod 브랜치 판으로 돈다** — migrate-prod 는 `--ref prod` 체크아웃의 스크립트를 쓴다. 고친 줄이 prod 브랜치에 먼저 있어야 하므로 「승격할 SHA 위에 한 커밋 → stg ff → prod push → migrate → 배포」. 배포 워크플로는 이미지 빌드 동안 migrate 가 먼저 끝나 멈춤 없이 지나갔다(늦으면 「첫 배포 정상 멈춤」 뒤 재실행).
- 다른 사람의 PR 이 dev 에 섞이면 승격 대상을 **우리 SHA 로 고정**하고, 고친 커밋은 dev 에 **일반 머지**(스쿼시하면 다음 dev → stg 가 ff 가 안 된다).
- 출처: [[para/projects/company/day/log/2026-12-11-day-room-memo-fix1|day-room-memo-fix1 회고]] §2

## 출처

- [[2026-11-12-prod-deploy-re1]] §2 「같은 서버 · 다른 스키마 prod 첫 배포」 — CENTURION_DAY `382827d5` · `0b2f8cff` prod fast-forward · deploy-prod run 43153893222 · migrate-prod 43154046130 · `40-architecture/deployment.md`

### Play 트랙 승격과 업로드 스크립트의 짝 고정 (DAY android-app)

- Play 는 같은 AAB 를 **내부 테스트 → 비공개 테스트(alpha) → 프로덕션**으로 승격한다. 다시 빌드하지 않는다. versionCode 는 늘기만 하면 되므로 트랙 사이에서 번호를 건너뛰어도 된다.
- 업로드 스크립트(`play_upload.py`)는 Developer API edits(`insert → bundles.upload → tracks.update → commit`) 를 묶고, 실패하면 edit 을 지운다. dry-run 은 commit 대신 `edits.validate`.
- **패키지와 트랙 짝을 표로 고정**했다(개발 앱 → internal · 정식 앱 → alpha). 프로덕션은 스크립트로 못 올린다 — 공개 출시는 사람이 Console 에서 승격한다.
- commit 은 됐는데 결과 다시 읽기만 실패하면 「성공 + 안내」로 끝낸다. 실패로 보이면 같은 versionCode 로 다시 올려 거절당한다.
- 출처: [[para/projects/company/day/log/2026-11-16-android-app|android-app 회고]]
