# [backend] 고침 3 — 전체 검사 실패 9

코디가 `scripts/check.sh --workers 2` 전체를 돌림: format 1(코디가 `ruff format tests/day/web/test_login_device.py` 로 고침) 뒤 **tests 9 failed · 4509 passed**. 로그: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/check-2.log` · 상세 `.local/checks/20261211-205716-96984/tests.log`(코드 워크트리).

1. `tests/day/test_constraints.py` 3건 — `work_shift_type(hospital_id, name)` 유일 사례 · 「유일 사례는 모델의 부분 유일 인덱스 전부다」(0050 이 유일 인덱스를 바꿨거나 새 표 유일 키가 사례 표에 없음 — 해피콜 · 스케줄 새 표 포함 전부 대조).
2. `tests/devtools/test_verification_formal.py` 5건 · `test_verification_sync.py` 1건 — 형식 검증 「검토된 원본과 지금 원본이 같다」 영수증. `board_transactions.py` · `write_settle.py` 등 검증 모델에 묶인 파일을 해피콜 입구가 바꿨다. **레포 문서(AGENTS.md · `scripts/devtools/` · `docs/`)에서 영수증 갱신 절차를 찾아 그대로 따른다**(검증 모델 자체를 바꿔야 하면 · 안전 함수 묶음이 깨진 거면 멈추고 보고 — 「if False」 · 「lock_visits」 음성 대조가 실패하는 이유를 먼저 밝혀라).

- 코드 버그 · 시험 표 · 영수증 중 무엇인지 근거와 함께. 시험은 `scripts/test.sh --workers 1 <파일>` 직렬. 템플릿 · js · styles 금지.
- 리포트: 같은 폴더 `be-fix-3-report.md`. 완료 보고 = 아래 §9(subject 「backend 완료: 고침 3」).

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
