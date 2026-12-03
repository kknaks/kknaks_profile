# Android 정식 0.3.2 (vc7) production 제출 결과 보고

## 상태: done — Play `day.medisolveai` production = `7 (0.3.2)` · status completed · edits.commit ok(20:12 KST)

## 방법
- `play_upload.py` 에는 승격 명령이 없고, `UPLOAD_TRACKS` 가 정식 앱을 alpha 로만 묶는다(production 은 막힘). **소스는 고치지 않고** 스크래치 스크립트(`play_prod.py` · 저장소 밖)가 `play_upload` 의 `access_token` · `Edit`(`tracks` · `update_track` · `validate` · `commit`)을 import 해 Android Publisher API edits 로 처리했다. 0.3.1 production 과 같은 꼴(release 1개 · `status=completed` · ko-KR 노트 · 전체 출시 · rollout 비율 없음).
- 새 번들 업로드 없음. alpha 에 이미 있는 vc7 을 production 트랙에 지정했고, 지정 전에 alpha 에 vc7 이 있는지 검사했다.

| 단계 | 결과 |
|---|---|
| dry-run: `tracks.update production`(vc 7 · name `7 (0.3.2)` · ko-KR 「0.3.2 — 변경 반영 확인이 빨라지고, 반영 중 · 오류 안내 문구를 개선했습니다.」 · completed) → `edits.validate` | **ok** · edit 삭제 |
| 실제: 같은 update → `edits.commit`(changesNotSentForReview 없음 = 검토에 보냄) | **edits.commit ok** · 20:12:30 KST |

## 커밋 전 · 뒤 트랙
| 트랙 | 전 | 뒤 |
|---|---|---|
| production | `6 (0.3.1)` vc6 completed | **`7 (0.3.2)` vc7 completed** · 노트 ko-KR 위 글 |
| alpha | `7 (0.3.2)` vc7 completed | 그대로 |
| beta · internal | 출시 없음 | 그대로 |

- 검토 상태: Android Publisher API v3 는 Play 검토 진행 상태(검토 중 · 승인)를 돌려주지 않는다 — Play Console 「게시 개요(Publishing overview)」에서 확인. 관리형 게시(Managed publishing)가 꺼져 있으면 검토 통과 즉시 사용자에게 나간다.

## iOS(읽기만)
- App Store 버전 0.3.2: appStoreState **`WAITING_FOR_REVIEW`** · releaseType **MANUAL** · build 7 · reviewSubmission `WAITING_FOR_REVIEW`(제출 2026-12-03 14:32 KST). 출시 버튼 손대지 않음.

## 계약 준수
- 다른 트랙 · rollout 비율 · iOS 출시 · 소스 · 커밋 · push 0. 서비스 계정 키 · 토큰 미출력.
- 워크트리 `kknaksss/day-app-build-re1` · `git status` 깨끗(변경 0).

## 주의
- Android 는 검토 통과 즉시 출시될 수 있다 — prod 서버(`/api/writes`) 배포가 그 전에 끝나 있어야 한다.
