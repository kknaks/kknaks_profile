# [backend] 고침 4 — 코드 검수 FAIL 1 · WARN 반영

근거: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-code-1-report.md` — 지적마다 파일:줄 · 실패 장면 · 권장. **코디 처분이 리포트 권장과 다르면 아래가 우선.** 같은 트리에 frontend 워커가 W12~W15 를 동시에 고친다 — 템플릿 · js · styles 금지.

| # | 처분 |
|---|---|
| F1 | `visit_detail` 에서 `access_for(view).phone` 이 거짓이면 `phone` · `additional_phone` = None(이메일 · SNS 는 기존 고객 화면 기준 그대로) · 시험 |
| W1 | `happycall_settle.py` 머리 주석에 전제(「write_confirm 길은 입구 ① 이 맡는다 · 전제 = pending_guards 빈 보호 · ① 이 재생보다 먼저」) + `confirm_sent` 로 `home()` 뒤 줄이 생기는 infra 시험 |
| W2 | `after_stages` 는 재생 결과에 `flow_step` 바뀜이 있는 방문만 맞춘다(지금 상태 기준 금지) · settle_hook 도 같은 기준 · 시험(주기 더한 뒤 무관한 쓰기 → 이미 귀가한 방문에 새 줄 없음) |
| W3 | 단계 시각이 없으면 **해피콜 줄을 만들지 않는다**(지어내지 않음) · SPEC-014 OQ 는 코디가 나중에 적음 · 시험 |
| W4 | 404 이고 DAY 에 없는 방문 = 짧게 한 번 더 읽음(`AGAIN` 표시 재사용) · 그래도 404 면 무시(info 로그) · 시험 |
| W5 | `drop_unsent` · `_types` 앞에 사용 중 종류 유무 한 질의(0 이면 그 뒤 질의 0) · reconcile 은 W2 대로 · `apply_schedules` query-count 시험 하나 |
| W6 | 그대로(같은 transaction = 스펙) — 처분 없음 |
| W7 | 목록 · 상세에 `require_active_staff` |
| W8 | 그 팀이 다시 낸 칸 중 충돌 아닌 칸의 열린 충돌 행 지움 · 순수 시험 |
| W9 | dry-run 도 기본 행 없음은 「실행 때 기본 행 넣음」으로 보고 종료 0(실행과 같게) |
| W11 | 화면 글자(`방문 후 …` · `선택한 진료항목 n개` · `없음`)를 `presentation` 으로 옮김 |
| W17 | 배선 시험: `apply_schedules` → 판정(① · before 비교 · kos 삭제) · `home()` · `undo_home()` · `mark_gone`(404 시험이 실제로 지우는지 · 지금 `deleted_at is None` 단언 고침) · `refresh_future_visit`(가드 · 한 번 더 · 새 고객 — Redis 는 가짜 가능) · 가드 판정을 글자 비교 대신 예외 종류로 |

- 시험 = `scripts/test.sh --workers 1 <파일>` 직렬 · ruff · mypy 1회.
- 리포트: 같은 폴더 `be-fix-4-report.md`(지적마다 처리 · 근거 · 시험 이름). 완료 보고 = 아래 §9(subject 「backend 완료: 고침 4」).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_d5be14d0-5dc7-4a9c-af1d-360439f9ea9a \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "backend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] backend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] backend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
