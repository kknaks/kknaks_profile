# [backend · 조사] KOS 데모 지점 웹 예약 내역 목록이 안 뜸 — `Cannot read properties of undefined (reading 'key')`

너는 **day `backend` 워커**다. **앞 맥락이 하나도 없다.** 이 파일만 따른다.

- 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/roles/day/backend/role.md` (+ 같은 폴더)
- 코드 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2` (`origin/dev` `7ed17b67`) — `AGENTS.md` 먼저
- **조사만 한다. 레포 파일 수정 · 커밋 금지. KOS 쓰기 금지(읽기만).** 스크립트는 `/private/tmp/day-kos-ui-crash/` 에만.

## 1. 증상 (사용자 11-30)

KOS 웹(데모 지점)에서 **예약 내역 목록이 안 뜬다.** 브라우저 콘솔:

```
TypeError: Cannot read properties of undefined (reading 'key')
    at Object.current (4153.798675bb7a642973.reservation-client_v26.1130.1.js:1:7126)
    at 5539.9ab6779720b7dbde.reservation-client_v26.1130.1.js:8:273204
    at lA (remoteEntry.js) … iI · iR · r8
```

(KOS 프런트 번들 `reservation-client_v26.1130.1` — 11-30 버전.)

## 2. 의심 (확인할 것 — 단정하지 마라)

오늘(11-30) 데모 지점에 평소와 다른 모양의 예약 · 고객 데이터가 많이 들어갔다. KOS 화면이 기대하는 칸(어떤 객체의 `key`)이 빠진 행 하나가 목록 렌더를 깨뜨렸을 수 있다. 후보:

- DAY 가 `reserve` 로 만든 예약(유입 `funnel` 빈 값 · 담당자 · `doctors: []` 등) — dev outbox: `psql service=day-dev`(SELECT 만) `external_outbox` 의 `path like '%reserve'` 본문
- 실물 확인 워커(be-probe-1)가 만든 시험 고객 · 예약 · 수납(같은 폴더 `be-probe-1-report.md` 「만든 시험 데이터」 — 12-03 취소 7건 · 오늘 P · R · S · T 귀가 · 문진 `+82` 로 바뀐 고객 국가번호)
- 문진 제출로 `phoneNumber.countryCode = "+82"` 가 된 고객(be-probe 4-R1b) · 빈 국가번호 500
- 사용자 테스트 고객 「YIM KIM LING SILVIA」(국적 HK → 앱 여권 스캔으로 CN) · 윤승현(실패 reserve)
- **KOS 자체 배포(11-30 새 번들) 문제일 수도 있다** — 그러면 우리 데이터와 무관

## 3. 할 것

1. 데모 지점 데이터 확인 먼저(`check_open_key_is_demo` 와 같은 확인) — 실패하면 멈춤.
2. KOS 웹 목록이 부르는 것과 같은 읽기(예약 내역 목록 · 일정 요약 — DAY `emr/kos/` 동기화 경로 · `get-schedule-summaries` 등)로 **오늘 · 앞날 · 최근 예약 목록**을 읽어, 행마다 키 모양을 비교한다. 다른 행에는 있는데 어떤 행에만 없는 / `null` 인 객체 칸을 찾아라(특히 `key` 를 가진 객체 · enum 코드 객체 — 유입 · 고객 유형 · 국적 · 예약 그룹 · 구역 · 상태 · 담당자).
3. 그 행이 누가 만들었나(DAY reserve · 실물 확인 스크립트 · KOS 화면) · 언제 — dev outbox 시각 · be-probe 리포트와 대조.
4. 가능하면 브라우저 없이도 재현 근거를 잡아라: 그 칸이 빈 행만 기간으로 걸러 읽으면 목록이 정상인지(KOS 웹을 직접 열 수 없으면 「확인 안 됨」).
5. 원인이 우리 데이터면: **고칠 방법 후보**(KOS 쓰기 경로 · 본문 — 실행은 하지 마라 · 코디 승인 뒤) + DAY `writes.py` 가 같은 행을 또 만들지 않게 하려면 무엇을 실어야 하는지.

## 4. 하지 말 것

KOS 쓰기 · 레포 수정 · 커밋 · dev DB 쓰기 · `~/.config/day/prod-*` · 다른 병원 키 · 사용자 브라우저 · 포트 · 프로세스. 값 · 토큰 · 개인정보 원문 출력 금지(키 모양 · O / X · id 앞 8자).

## 5. 리포트

`/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/be-kos-ui-crash-1-report.md` — 결론 한 줄(우리 데이터 / KOS 자체 / 확인 안 됨) · 문제 행 표(id 앞 8 · 만든 쪽 · 빠진 칸) · 근거 · 고칠 후보 · DAY 재발 막기 후보.

## 6. 완료 보고

브리프 §9 두 명령 그대로(subject 「backend 완료: KOS 웹 목록 오류 조사」). 막히면 `[질문] backend:` 로 코디 터미널에.
