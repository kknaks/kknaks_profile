# [frontend] 고침 4 — 사용자 피드백 2 : F1 · F2 화면 · F3 · F4 · F5 · F6 화면

원천 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/user-feedback-2.md` · 계약 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/contract-fb2.md` · F6 와이어 = 계약 머리의 아티팩트(로컬 사본 html 을 브라우저로 열어 그대로 — 부품 · 클래스는 그 파일이 쓰는 day.css 부품). backend 가 같은 계약으로 API · 데이터를 동시에 만든다(파이썬 파일 금지). API 경로 · 칸 이름이 계약과 다르면 `be-fix-9-report.md` 를 따른다(없으면 계약대로 짓고 끝에 맞춤).

- **F1** 원내 현황 사이드: 「고객」 탭에 갔다가 「직원」 탭을 누르면 안 열림 → 고침. 예약 현황 사이드 탭 전환도 같이 시험.
- **F2** 원내 현황 직원 사이드(`partials/hospital_board_side.html`): 팀 다섯 묶음(원장 | 상담실장 | 코디 | 간호 | 관리) · 이름 옆 `badge` = `day-badge day-badge--solid day-badge--gray`(스케줄 상세 뱃지와 같은 꼴 — 그 마크업 그대로).
- **F3** 토스트가 모달 · 어두운 배경 뒤에 뜸 → 토스트가 늘 맨 위. 토스트 · 모달(`dialog` top layer 포함) · 오버레이 z-index 를 **쓰는 곳 전부 grep** 해서 모든 모달에서 맨 위인지(예약 모달 · 고객 정보 · 해피콜 설정 · 시술실 · 확인 창). 사용자 재현 = 예약 현황 예약 모달에서 상태 바꿈.
- **F4** 탭 글자 · 순서: 원내 현황 사이드 「직원 | 고객」 → **「직원 현황 | 고객 현황」** · 예약 현황 사이드 `#res-side-tab-here` 「원내 현황」 → **「고객 현황」** + 옆에 **「직원 현황」** 탭 새로 → 「공지 / 예약 | 고객 현황 | 직원 현황」. 예약 현황 「직원 현황」 내용 = 원내 현황 직원 사이드 부품 재사용(따로 짓지 않음 · 같은 쓰기 버튼 동작).
- **F5** 근무 설정 모양 = 시안 `reference/2026-12-03-day-design/pages/manage/schedule/work-settings.html`(프로필 워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/`) 과 같게 — 표 머리 배경 옅은 회색 · 줄 높이 · 「같이 볼 팀」 머리 왼쪽 정렬. 시안 렌더 비교 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/qa-shots/F5-work-settings-design.png`.
- **F6** 근무 유형 CRUD 화면(와이어 그대로): 평소 = 글자(시각 · 입력 상자 없음) · 칸 = 근무 유형 · 시작 · 끝 · 출근 · 뱃지 · 사용 여부(`day-switch` · 누르면 바로 저장) · [수정] / 위 오른쪽 [등록](`ms-btn ms-btn--gray ms-btn--ss` — 해피콜 설정과 같음) · **모달 없음** — [등록] = 표 맨 아래 새 행 입력 상태 · [수정] = 그 행이 그 자리에서 입력 상태 · 행 끝 [취소] [저장] · 한 번에 한 행만(그동안 다른 [수정] · [등록] 꺼짐) · 뱃지 칸 = [구분 combobox 8개] [문구 입력] [견본 — 구분 색 + 문구 바로 반영] · **시각 = DAY combobox(예약 등록 「귀가희망시각」과 같은 `ui.combobox` · 30분 단위 24시 「HH:MM」 · 「선택」 = 빈 값) · 브라우저 `input type=time` 금지** · 쉼 3종(휴무 · 휴가 · 대체 휴무)이면 시작 · 끝 칸 비움 · 출근 뱃지 없음 · 이름 빔 = [저장] 꺼짐(안내 글자 없음) · 409 = 기존 오류 표시 꼴 · 비활성 행 = 흐림. 줄 순서 끌기는 평소 행에서 그대로. 스케줄 등록 물감 목록이 서버 데이터(비활성 빠짐)를 따르는지 확인.
- 새 화면 글자 짓지 않음(와이어 · 계약 · 사용자 말에 있는 글자만). 소스 = `backend/day/js/` · `styles/` · 템플릿 — 생성물은 빌드로.
- 빌드 · `npm check` · `scripts/test.sh --pure` 관련만 직렬. 로컬 11440 스크린샷(F1 · F2 · F3 · F4 두 화면 · F5 · F6 평소/등록/수정/비활성)을 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/qa-shots/fb2-*.png` 로. 로컬 스택 재시작 금지 — backend 변경은 코디가 재시작 뒤 반영되니 F6 · F2 실물은 그 뒤 QA 가 본다(지금은 화면만).
- 리포트 `fe-fix-4-report.md`. 완료 보고 = §9(subject 「frontend 완료: 고침 4」).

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
