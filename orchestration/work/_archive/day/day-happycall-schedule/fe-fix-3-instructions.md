# [frontend] 고침 3 — 해피콜 설정 모달 진료항목 표 「기기」 칸

근거: QA 스크린샷 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/qa-shots/H1-modal-selected-items.png` · 시안 대조 `qa-shots/H1-modal-design.png`. 설정 모달(등록 · 수정 둘 다) 선택 진료항목 표에서 「기기」 칸이 좁아 값이 글자 단위로 꺾인다(BBL / HER / O).

- 시안 표 칸 폭 · 줄바꿈과 같게 고친다. 값이 한 줄로 보이게(칸 폭 확보 또는 `white-space: nowrap` + 말줄임 — 시안 쪽을 따른다). 다른 칸(진료항목 · 시술 · 약물 등)도 같은 증상이 있으면 같이.
- 이 표 쓰는 곳 전부 grep 으로 세고 시작(등록 모달 · 수정 모달 · 그 외). 새 화면 문구 짓지 않음. 소스는 `backend/day/js/` · `styles/` — 생성물(`static/`) 은 빌드로만.
- 빌드(`scripts/build-js.sh` · `build-css.sh`) · 로컬 스택 `http://127.0.0.1:11440` 에서 모달 열어 스크린샷 1장(`qa-shots/H1-modal-fix3.png`) · npm check 1회. 시험은 직렬.
- 리포트 `fe-fix-3-report.md`. 완료 보고 = §9(subject 「frontend 완료: 고침 3」).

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
