# [qa] dev 기능 검수 — A 방 배정 되돌림 · B 예약 모달 직원 메모 · 특이사항 (dev `b5e78b7c` · #364) — **리포트만 · 수정 금지**

너는 **day `qa` 워커**다. **너는 앞 맥락이 없다.** 먼저 역할 문서를 읽어라:

- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/roles/day/qa/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

**사용자 지시: 기능 검수 후 리포트까지만. 코드 · 설정 · DB 수정 금지(코드가 꼬인다).** FAIL 이 나와도 고치지 말고 재현 절차만 적어라.

코드(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1` (dev 머지 `b5e78b7c` 와 같은 내용).

## 1. SSOT

- 결정표 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/_RESUME.md` §2(취소선 = 취소된 결정)
- Delivery `gh issue view 361 -R MediSolveAIDev/CENTURION_DAY` · `gh issue view 362 -R MediSolveAIDev/CENTURION_DAY`(완료 조건)
- SPEC(#990 · `/Users/kknaks/orca/workspaces/mediness-mediness/day-room-memo-fix1-spec`): `spec-002` 개정 ㊹ · 규칙 12 · 17 · 28 · 41 · X41 · X42 / `spec-007` 고침 24(+ 고침 1) / `spec-000` ㉒ · ㉓
- **승인 시안(화면 정본)**: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/design/shots/M1 ~ M8-after.png` · `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/design/review.html`
- 검수가 짚은 「직원이 실물에서 만날 자리」: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/review-1-report.md` · `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/review-2-report.md` 끝 절

기대는 개념: 해당 없음.

## 2. 환경

- **dev 웹** `https://day-dev.medisolveai.com` — 배포가 끝났는지 먼저 확인(화면 · 버전). 로그인 = `~/.config/day/dev-login.local.json`(값 출력 금지).
- **KOS 웹** = 데모 테넌트(dev 와 같은 지점) — 로그인은 **테스트 계정** `~/.config/day/kos-test-account.env`(DAY 시스템 계정 쓰지 마라 · 5기기 한도). **데모 지점이다. 로그인이 기기 한도로 막히면 그 계정의 가장 오래된 세션을 로그아웃하고 로그인해라(사용자 허락).** 끝나면 **KOS · DAY 로그아웃**.
- dev DB 는 **SELECT 만**(`psql service=day` · 스키마 `day_dev` · 터널 `ssh -f -N day-db`) — visit · visit_task · external_outbox · event_log · customer · customer_memo. 값 · 비밀 출력 금지.
- 헤드리스 Playwright 1440×900 · ko-KR · 스크립트는 scratchpad. 스크린샷 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/qa-shots/`.
- 데이터: 기존 데모 방문을 화면 조작으로 쓴다. 모자라면 **DAY 화면에서** 예약을 만들어도 된다(한국어 이름 · 「방 배정」 기타 작업 · 리포트에 만든 것 목록). KOS 에 새 고객을 직접 만들기 전엔 [질문].

## 3. 시나리오

### A — 방 배정 (#361)
| # | 할 것 | 기대 |
|---|---|---|
| A1 | 방 있는 방문을 시술 대기로(또는 시술 시작) | 카드 방 열린 「방 배정」 완료(KOS 웹 · DB) — 시술이 다 끝났어도 갈래 없이 |
| A2 | DAY 에서 마지막 카드 시술 [종료] | **「방 배정」 새로 안 생김**(outbox `add-flow-tasks` 0 · 30초 · 회차 3번 지나도) · DAY 판은 카드 방 점유 그대로 · KOS 는 그 방 빈 방(X42 — 의도) 스크린샷 |
| A3 | KOS 웹에서 마지막 시술 완료 | 동기화 뒤에도 「방 배정」 안 생김 |
| A4 | [점유 이동] | 원래 방에 「방 배정」 · 나머지 작업 새 방(규칙 28 ①) · 바로 발송(지연 초) |
| A5 | [귀가 대기](DAY) | 남은 「방 배정」 완료 · DAY 원내 현황에서 「접수/귀가」 방으로(방 설정 매핑) · 카드 방 비워짐 |
| A6 | 배포 직후 잔여 | hold 「방 배정」(`room_assign.auto_hold`)이 남은 방문이 있나 · 쓰기 실패 토스트 · 409 없나(X41 · review-1 W2) |

### B — 예약 상세 모달 (#362)
| # | 할 것 | 기대 |
|---|---|---|
| B1 | 예약 · 접수 · 귀가 완료 등 상태별 모달 열기 | 시안 M1 ~ M8 과 대조 — 2열 순서 · 동행 맨 아래 전체 폭 · 예약메모 152px · 건강정보(· 특이사항) 아래 직원 메모 · 문구 새로 0. 장면마다 실물 | 시안 나란히 |
| B2 | 예약 모달에서 메모 추가 · 수정 · 별표 · 삭제 · [더 보기] · ⋮ · [메모 추가] 열린 동안 ⋮ 숨김 · 토스트 | 고객 차트와 같은 동작 · DB `customer_memo` 반영 |
| B3 | **고객 차트 회귀**(review-2 W1) — 고객 차트(예약 모달 이름 버튼 · 고객 관리)에서 같은 메모 동작 전부 | 전과 같음 |
| B4 | 겹쳐 열기 — 예약 모달 위 고객 차트에서 메모 쓰기 | id · 토스트 안 섞임 · 차트 닫은 뒤 예약 모달 목록은 다음 다시 그리기 때 맞음(알려진 것) |
| B5 | 메모 칸 열고 쓰는 중 다른 세션/탭에서 그 방문 조작(SSE) | 쓰던 글 안 사라짐 · 칸 닫으면 한 번 다시 그림(OQ-D104) |
| B6 | 메모 권한(#363 `customer.memos`) — 가능한 계정 범위에서 쓰기/읽기 | 읽기면 쓰기 단추 없음 · 숨김이면 블록 없음(계정이 없으면 「확인 못 함」) |
| B7 | 특이사항 — 차트 744(JANG CHAN) | **코디가 배포 뒤 백필(`--stage kos_keys`)을 돌린다 — 그 뒤** 모달 「특이사항」 줄에 KOS 고객 상세 값이 보임 · DB `customer_notes` 채워짐. 백필 전이면 기다렸다가 다시 |
| B8 | 특이사항 — 오늘 예약만 있고 접수 전 고객 | KOS 고객 상세에 특이사항이 있는 그런 고객 1건(없으면 KOS 테스트 계정으로 오늘 예약 고객 하나의 특이사항을 넣어도 된다 · 넣은 것 기록) → 다음 1시간 회차 뒤 보이는지(회차 시각 기록 · 못 기다리면 「대기 중」) |

## 5. allowed_paths

- read-only(레포 · DB) · 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/qa-1-report.md` · 스크린샷 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/qa-shots/`

## 6. 리포트

판정표(PASS / FAIL / 확인 못 함) · FAIL 재현 절차 · 시안 대조 스크린샷 · 실측(초) · 만든/바꾼 데이터 목록 · 되돌린 것 · 사용자에게 보여 줄 장면.

## 7. 금지

코드 · 설정 · DB 쓰기 · 서버 재시작 · prod · 실 명동점 · 로컬 스택 · 값/토큰/실명 출력. **고치지 마라 — 리포트만.**

## 8. 검증

```
시나리오별 PASS/FAIL 표 · 브라우저 실물 스크린샷 · FAIL 재현 절차 · 키/토큰/실명 0
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --from term_44a29f56-d7e4-4591-85c1-82f546015cfd \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "qa 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 \
  --text "[worker_done] qa 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[질문] qa: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
