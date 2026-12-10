# [researcher] prod 명동점 KOS 공개 문진 약관 개수 확인 — 읽기 1회

너는 day researcher 다. 앞 맥락 없음. 역할 문서 `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/researcher/role.md`.
사용자 승인(12-09 「응」): **prod 명동점** KOS 공개 API `visitor/open/v1/queries/get-questionnaire-agreements`(본문 `{}`) 를 **1회만** 호출해 약관 몇 개 · 각 `type`(PERSONAL_INFORMATION · ADVERTISEMENT …) · `required` 만 확인한다.

- 코드 경로: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1/backend/day/emr/kos/identity.py:51-52 · :237-248`(`client.open`) — 같은 방식(공개 키 헤더 · 브라우저 UA 등)을 코드에서 읽고 따라 한다.
- prod 값 위치 후보(레포 밖 · **값 출력 · 복사 금지**): `/Users/kknaks/.config/day/`(`prod-values.local.json` · `prod-kos-system.local` 등) · 없거나 명동점 공개 API 키가 안 보이면 **호출하지 말고** 「키 위치 확인 안 됨」으로 보고. prod VM · Key Vault 에 접속하지 마라.
- 호출 1회만 · 쓰기 0 · 시스템 로그인 쓰지 마라 · 약관 본문 글은 리포트에 길게 붙이지 말고 제목 · type · required · 글자 수만.
- 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/prod-agreements-check.md`(몇 줄).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher(prod 약관) 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 \
  --text "[worker_done] researcher(prod 약관) 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
