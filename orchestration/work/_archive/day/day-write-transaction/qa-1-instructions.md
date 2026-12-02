# [qa] 로컬 웹 실물 확인 — 상담 만들기 본문(M1) + 쓰기 원칙 화면 흐름

너는 day `qa` 워커다(역할 문서 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/roles/day/qa/role.md`). 코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction`(PR #318 `1561f183` · 코드 수정 금지 · 테스트 · 스크립트는 `/private/tmp/day-qa1/`).

## 로컬 스택 + KOS 데모 지점
- 로컬 스택을 띄워 데모 지점에 붙인다(`docs/development/local-kos-demo.md` · `scripts.devtools.local`). **시스템 계정 자리에도 직원 테스트 계정 `~/.config/day/kos-test-account.env`(imkrmin)을 넣는다** — 공유 시스템 계정은 5기기 한도가 차 있고 prod · dev 서버가 쓴다(절대 쓰지 마라). 값은 출력 · 로그 · 리포트에 옮기지 마라. 로컬 env 는 `/private/tmp/day-qa1/` 에 두고 레포 파일은 고치지 마라.
- 사용자 포트 · 프로세스 금지 — 로컬 스택은 네가 띄운 것만 · 쓰지 않는 포트. 끝나면 스택 내리고 **imkrmin 의 `(local)` 로그인 해제**.
- 데모 테스트 고객만(「테스트」 `visitorId 6b0e6ad57d1d849ac16e9f52` · E2E 시험 고객 `6b083e1b7d1d849ac15516cd`). 새 예약이 필요하면 이 고객으로 만들고 끝나면 취소.

## 확인할 것(브라우저 · 화면에서 직접)
1. **M1 상담 만들기 본문** — 상담이 없는 예약을 만들어(테스트 고객) 예약 상세에서 **상담사 지정**(= `create-consultation`) → KOS 2xx · 다시 읽기 맞음 · 화면 반영. 그리고 그 예약에서 상담 메모(첫 상담) 고치기.
2. 쓰기 원칙 화면 흐름: 현황판 방 이동 → **[복귀하기]가 바로(1 ~ 2초) 켜지나** · 반영 대기 중 같은 방문 다른 조작 = 409(토스트 글자 비어 있음 — 화면이 어떻게 보이는지 스크린샷) · 예약 상세 쓰기 1종 · 공지 저장 · 사진 올리기/지우기 · 펜차트 없음(웹 화면 없음).
3. 각 단계 스크린샷 + 서버 로그 · `external_outbox` 상태(DB 읽기).

리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/qa-1-report.md` + 스크린샷 `qa-1/`(같은 폴더). 「사용자가 실물에서 만날 자리」(이상해 보이는 화면) 목록. 완료 보고 두 채널(subject 「qa 완료: 로컬 웹 실물」).
