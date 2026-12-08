# [researcher] 룸 타입 데이터 구조 조사 — 예약 현황 · 시술 현황이 실제로 읽는 테이블 기준 (read-only)

너는 day `researcher` 워커다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/researcher/role.md`(+ 같은 폴더 문서).
작업 워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황`(코디 워크트리 · 리포트 1개만 만든다). ⚠ 너는 맥락이 없다 — 아래가 전부.

## 0. 먼저 읽을 것
- 앞 조사 리포트: `orchestration/work/day-room-board/survey-room-db-report.md` — 특히 §5(고객 위치) · §7(방 안 직원 · 직원 상태) · §1 ~ 2(zone · room · KOS 동기화). **여기서 이미 확인한 것은 다시 캐지 말고 인용**하고, 이번 질문에 모자란 것만 더 판다.
- `orchestration/work/day-room-board/_RESUME.md` §2 결정 표(룸 타입은 우리 DB · 방은 타입을 상속 · 정원은 방 칸 · 룸 타입은 구역 무관).
- 지금 설정 시안: `orchestration/work/day-room-board/design/settings-rooms-v4.html` 의 룸 타입 예시(접수데스크 · 상담 데스크 · 의국 · 대기실 · 관리실 · 시술실 + 「영역 접수 / 시술」 · 「배치 직원」 · 「보일 고객」) — **이 칸들은 코디가 근거 없이 지은 것**이다. 맞는지 데이터로 판정하라.
- 코드: CENTURION_DAY canonical `/Users/kknaks/git/CENTURION_DAY` — `git fetch origin dev` 만(pull · checkout 금지). 읽기는 `git show origin/dev:<경로>` · `git grep … origin/dev`. sha 를 리포트 머리에.
- DB: dev(볼 수 있으면 prod) — ssh `day-db` 터널(로컬 15432) · `SET default_transaction_read_only = on` · SELECT 만 · 비밀값 · 개인정보(이름 · 전화) 리포트 금지(개수 · 분포만).
- 화면 기준판(정적): `reference/2026-12-03-day-design/pages/status/reservation-board/` · `pages/status/procedure-board/` · README.

## 1. 배경(사용자 2026-12-07)
원내 현황 = 병원 도면의 칸마다 「지금 그 공간에 누가 있나」. 사용자 말:
- 예약 현황에서 상태를 바꿔 **상담사 · 관리실 배정** → 그 방에 고객 + 상담사
- **의사 호출 → 수락** → 그 의사가 그 방에 들어간다
- 의사 없이 **간호 · 관리가 바로 시작** → 그 직원이 들어간다
- 접수데스크엔 출근한 코디 · 의국엔 출근한 원장 · 상담 데스크엔 출근한 상담실장 · 대기실엔 접수 뒤 관리실 배정 안 된 고객 + 귀가 대기 · 시술실엔 고객 몇 명까지(정원)
- **룸 타입을 「직원 / 고객 / 혼합」으로 나눠야 하지 않나** — 의국을 「시술 영역」으로 둔 것은 틀렸다(시술이면 고객도 들어오는 것 아니냐)

## 2. 조사할 것 — 질문마다 답 + 근거(파일:줄 · SQL · 실제 개수)
1. **예약 현황 · 시술 현황 · 예약 현황 오른쪽 「원내 현황」 탭이 실제로 읽는 것**: 화면별로 「고객 · 직원 · 장소(방 · 구역) · 상태」를 어느 쿼리 · 테이블 · 칸에서 읽는지 표(`queries/board.py` · `queries/reservation_inhouse.py` · `presentation/board_room_view.py` · 예약 현황 쿼리 등 grep 으로 전부).
2. **고객이 있는 자리**: 내원 상태(`visit.flow_step` 값 전부 — 코드 enum 과 실제 분포)마다 고객이 물리적으로 어디에 있다고 데이터로 말할 수 있나(방 있음 / 구역만 / 없음). 「관리실 배정 전」 · 「귀가 대기」를 칸 조건으로 정확히 쓰면 무엇인지(SQL 조건).
3. **직원이 있는 자리**: 직무(`job_role` 이름 · `tags` 실제 값 전부)마다, 그 직원이 「지금 어느 방에서 누구를 응대 중」인지 데이터로 이을 수 있는 관계(상담 · 작업 담당 · 호출 수락 · 시스템 계정 등)와 그 관계가 생기고 끝나는 시점. 출근 데이터 유무(앞 리포트 인용 가능).
4. **실제 방(KOS 방) 분류**: dev · prod 방 이름 전부를 보고, 고객이 실제로 배정된 적 있는 방 / 없는 방(`visit.room_id` · `visit_task.room_id` · `started_room_id` 실제 개수) — 어떤 방이 「고객 방」인지 데이터로.
5. **룸 타입 분류안**: 위 1 ~ 4 로, 공간 후보(접수데스크 · 상담 데스크 · 상담실 · 의국 · 대기실 · 관리실 · 시술실 · 회복실 · 레이저실 · 트윈 …)마다 **직원 / 고객 / 혼합** 중 무엇인지와, 그 칸에 **고객을 앉히는 데이터 조건** · **직원을 앉히는 데이터 조건**을 표로(조인 · 칸 · 조건). 데이터로 못 정하는 칸은 「확인 안 됨 / 규칙 필요」.
6. **room_type 테이블에 필요한 칸**: 5 를 담으려면 어떤 칸이 필요한가(예: 종류 직원 / 고객 / 혼합 · 보일 직무 · 보일 고객 상태 · 배정 가능 여부 …) — **선택지와 각 영향**만. 시안의 「영역 접수 / 시술」이 필요한지 판정.

## 3. 범위 제약
- **결정하지 않는다.** 판단이 필요한 것은 리포트 끝 「사용자가 정할 것」에 선택지 + 영향.
- 코드 · DB · 문서 · 시안 수정 금지 · 커밋 금지.

## 4. allowed_paths
- `orchestration/work/day-room-board/survey-room-type-report.md` (리포트 1개만 생성)

## 5. 검증
```
질문 1 ~ 6 답 + 근거(파일:줄 · sha · SQL · 개수) · 확인 못 한 것 「확인 안 됨」 · 비밀값 0 · 개인정보 0 · git status 에 리포트 1개만
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_b21364a2-87cb-4ad2-a408-12187bb5e3b7 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: 룸 타입 데이터 구조 조사" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 \
  --text "[worker_done] researcher 완료 — 룸 타입 데이터 구조 조사. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
