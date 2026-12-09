# [reviewer] 코드 검수 3 — 반영 시간 1초 안 (WP0~3 · 소켓 확인 · 연쇄) + 소켓 리스너 최종

너는 **day `reviewer` 워커**다. **너는 앞 맥락이 하나도 없다.** 먼저 역할 문서:
- `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더) · 코드 레포 `AGENTS.md`

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket` (read-only) — 검수 대상 = **커밋 bca8fdd1(소켓 리스너 · 이미 검수 2 WARN 통과) 이후의 미커밋 변경 전체**(`git diff` + 미추적 파일).
⚠ 같은 워크트리로 코디의 로컬 실물 스택이 떠 있다(`.run/` · 11240) — 건드리지 마라. Docker 시험은 돌리지 마라(test.sh --pure 만).

## 1. SSOT
- SPEC: `/Users/kknaks/orca/workspaces/mediness-mediness/day-kos-socket-spec/products/day/20-spec/spec-000-data-model.md` 개정 ⑭ · ⑮ · `spec-012-kos-schedule-socket.md` 고침 3~6
- 조사: `research-latency-1s.md` · 실측: `measure-after/` · `measure-after-2/` · `measure-after-3/summary.md`(최종 통과: 중간값 451ms · 최대 1167ms)
- backend 리포트: `be-report-2.md` 「추가 지시 3~10」 · 발주서 `backend-instructions-3.md` ~ `-10.md`
(모두 `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/` 아래)

## 2. 판정할 것 — 운영 동기화 · 쓰기 경로를 바꾼 L3 변경. 데이터가 틀어지는 길을 가장 엄하게.
1. **WP1 옛 스냅샷 가드**: 확인이 병원 잠금 없이 방문 잠금만 쓰는데, 회차가 읽은 옛 스냅샷이 방금 확인된 값을 덮는 길이 없는가(경계 · 시간 비교 기준 · 시계).
2. **WP2 바뀐 방문만**: 방문 지문(Redis)이 틀리거나 사라질 때 반영이 빠지는 길(지문 만료 · 60초 전체 · 사라짐 판정 · 병원 단계 두 번째 transaction 실패 시).
3. **WP3 순서 키 병렬**: 같은 방문 순서 · F1 409 · 이중 발송 · 토큰 갱신 공유 · 동시 상한.
4. **소켓 확인**: 옛 이벤트 가드 · 이벤트가 확인 조건을 못 담을 때 다시 읽기로 넘어감 · 소켓 확인과 다시 읽기의 이중 확인(전이 1번) · payload 를 사본에 쓰지 않음.
5. **연쇄**: taken_by_signal 멈춤 · 0.2/0.4/0.8/1.6 · 6초 상한 · 실패 시.
6. 잠금 순서 · 데드락 가능성(방문 잠금 · 순서 키 · 병원 잠금 조합).
7. 계측 로그에 값 · 토큰 · 고객 정보 없음.
8. SPEC ⑭ ⑮ 와 코드 일치 · 범위 밖 변경 없음 · 시험이 회귀를 잡는가(핵심 2~3개 되돌려 실패 확인 권장).

## 3. 산출
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/review-report-3.md` — 항목별 PASS/WARN/FAIL + 파일:줄 · 종합 · FAIL 이면 고칠 것 · 「dev 배포 뒤 직원이 만날 자리」.
- 검증: `./scripts/test.sh --pure backend/tests/day/emr backend/tests/day/board backend/tests/architecture` 1회.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --from term_2818607b-d127-4581-a26c-99b1e937062b \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료(코드3): <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
