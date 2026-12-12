# [frontend] 고침 1 — 코드 검수 화면 WARN

근거: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-code-1-report.md` W12 ~ W15(+ W10 은 사용자 최종 확인 — 손대지 마라). 같은 트리에 backend 워커가 고침 4 를 동시에 — 백엔드 파일 금지(`presentation/` 글자 이동도 backend 몫).

| # | 처분 |
|---|---|
| W12 | 방문 상세 고객 카드를 원내 현황과 **같은 부품**(`reservations_parts.inhouse_card` 매크로 등)으로 부른다 · 손 복사 마크업 제거. 빈 값 글자는 SPEC-014(「없음」) 그대로 — 부품이 `—` 를 내면 인자로 바꿀 수 있는지 보고 · 원내 현황 화면 회귀 0 |
| W13 | 수정 키 · 새 탭으로 상세 링크를 열면 껍데기 있는 고객관리 페이지가 그 상세를 연 채로 뜨게(라우트는 backend — 쿼리 하나 `?detail=<visitId>` 로 목록 페이지가 상세를 여는 방식이면 JS · 템플릿만으로 되는지 보고 · 라우트 바꿈이 필요하면 멈추고 보고) |
| W14 | 앞 요청 취소 또는 진행 중 무시 · 두 번 붙지 않게 |
| W15 | `happycall.css` 의 `.cc-calendar-*` 덮어쓰기 제거 — 공용 달력 그대로(시안과 다르면 차이 목록만 보고) |

- 빌드 · 화면 시험 · npm check 1회씩. 리포트: 같은 폴더 `fe-fix-1-report.md`. 완료 보고 = 아래 §9(subject 「frontend 완료: 고침 1」).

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
