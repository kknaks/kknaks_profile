# [frontend] 해피콜/리마인드 화면 — Delivery #370 WP H5

같은 터미널이라 스케줄 화면(S4) 맥락이 남아 있다. 이번엔 **해피콜 화면**이다. 규칙(#369 모듈 구조 · names.js 끝 한 줄 · app.css @import 끝 한 줄 · 빌드 스크립트 · 시안 글자 그대로 · 지은 글자 0 · 인라인 스크립트 0 · 시험 직렬)은 앞과 같다. 작업 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule` — **이제 이 트리에 다른 워커 없음**.

## SSOT
- **화면 정본 = 시안**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/pages/manage/manage-happycall.html`(설정 목록 · 모달 — 폭 720 · 몸 스크롤 없음 · 진료항목 표만 스크롤 · 주기 숫자 칸 28 + [추가] → 태그 · 검색 옵션 한 줄 · [전체|선택] 보기 탭) · `pages/customer/happycall.html`(목록 · 오른쪽 사이드 「기간 요약」 · 「상세」) + 같은 폴더 js · `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/HAPPYCALL.md` §2.
- **사이드 = 예약 현황 사이드와 같은 틀 · 같은 높이** · **「상세」 = 원내 현황 사이드 「상세」와 같은 마크업 · 클래스** — dev 템플릿 `backend/day/templates/partials/hospital_board_side.html` · `hospital_board_detail.html`(사본 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-happycall/code-ref/`)을 **열어서 마크업 · 클래스 그대로** 쓴다(새로 짓지 마라).
- **계약**: `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec/products/day/20-spec/spec-014-happycall.md` + BE 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/be-happycall-1-report.md` **§FE 계약**(라우트 · 템플릿 이름 · `happycall_json` · `detail_json` · 쓰기 몸통 · 오류). 바꿔야 하면 멈추고 보고.

## 할 것
1. 템플릿: `happycall_settings.html` · `customer_happycall.html` · `partials/customer_happycall_list.html` · `partials/customer_happycall_detail.html`
2. JS 새 모듈(설정 모달 · 진료항목 검색 · 목록 · 체크 · 기간 요약 도넛/막대 · 상세 열기) + names.js 끝 한 줄 · CSS 새 파일 + app.css 끝 한 줄 · 빌드
3. 목록 H1~H4(`/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-chatting/design-feedback.md` 82행~) 유지 · 빈 값 「없음」 · 동의 파랑/미동의 빨강 뱃지 · 고객 이름 = 링크 + 클릭 가로채기
4. 화면 테스트(TestClient 전체 페이지 · HX 조각 · json 실림)

## allowed_paths
`backend/day/templates/` · `js/` · `styles/` · `static/`(생성물 · 스크립트로) · `backend/tests/day/` 화면 테스트 — 백엔드 코드 금지 · 스케줄 화면은 회귀만 확인.

## 검증
```
uv run pytest -q <네 화면 테스트만> 1회 · build-js · build-css 1회 · 프런트 lint 1회 · 마지막에 scripts/check.sh 의 프런트 부분 1회(있으면). 인라인 스크립트 0 · 사용자 포트·프로세스 금지 · 실행 못 한 검증은 사유와 함께 pending
```

## 보고
`/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/fe-happycall-1-report.md` — 장면별 대응 표 · 시안과 다른 곳 · 원내 현황 상세 마크업 재사용 확인(클래스 목록 diff). 완료 보고는 아래 §9 두 명령(subject 「frontend 완료: 해피콜 화면」).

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
