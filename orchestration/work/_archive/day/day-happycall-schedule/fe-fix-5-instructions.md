# [frontend] 고침 5 — 사용자 결정 3: 기본 근무 유형 잠금 화면 · 해피콜 409

계약 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/contract-fb3.md` D1 화면 · D3 · D4 화면. backend 가 동시에 API · 글자를 만든다(파이썬 금지 · 글자는 서버 토스트 조각 그대로 — JS 에 글자 짓지 않음).
- D1: 근무 설정 기본 유형 행(`isDefault`) [수정] = 이름 · 구분은 글자 그대로 · 시각 · 문구만 입력 · 사용 여부 스위치 켜진 채 disabled. 일반 유형은 그대로.
- D4: 해피콜 설정 모달 저장 409 → 모달 안 닫힘 · 서버 토스트.
- D3: 근무 유형 쓰기 · 해피콜 쓰기 오류 토스트가 서버 글자대로 보이는지.
- 빌드 · npm check · test.sh --pure 관련 직렬 · 스크린샷(정적 렌더 가능) `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/qa-shots/fb3-*.png`. 스택 재시작 금지.
- 리포트 `fe-fix-5-report.md`. 완료 보고 = §9(subject 「frontend 완료: 고침 5」).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_a37f00f8-75ce-4e83-88c2-6b9e61b32964 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "frontend 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] frontend 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] frontend: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
