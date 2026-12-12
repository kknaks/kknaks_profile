# day-happycall-schedule — frontend 고침 5(사용자 결정 3: D1 화면 · D3 · D4 화면) 결과 보고

## 상태: done(커밋 없음 · 파이썬 업무 파일 0 · 스택 안 건드림)

- 워커: day frontend · task_38953efd4a11 · 2026-12-12 · 근거 `contract-fb3.md` D1 · D3 · D4

## 처분

| # | 처분 | 파일 |
|---|---|---|
| D1 행 | 기본 유형(`is_default`) 행의 사용 여부 스위치 = 켜진 채 `disabled`(서버가 그림 · 클릭 위임이 `btn.disabled` 면 무시 → PUT 안 나감). 행 값 JSON 에 `"default"` 더함 | `templates/work_settings.html` |
| D1 [수정] | 입력 행 템플릿에 글자 자리 `<span data-sc-type-name-text hidden>` · `<span data-sc-type-cat-text hidden>` 더함. `wsFix`: 기본 유형이면 이름 입력 상자 · 구분 combobox 숨기고 그 자리에 글자(구분 글자 = combobox 옵션 글자 그대로 — JS 에 글자 0). 시각 combobox · 문구 입력만 입력. 포커스 = 문구 칸. 저장 body 는 이름 · 구분을 원래 값 그대로 보냄(바꾸려 할 때만 422 — 계약). 일반 유형 [수정] · [등록] 그대로 | `templates/work_settings.html` · `js/schedule-settings.js` |
| D1 CSS | `.sc-kinds .sc-type-in[hidden]` · `.sc-kinds .day-combo[hidden]` = `display:none`(기존 hidden 규칙 줄에 더함 · 새 색 0) | `styles/schedule.css` |
| D3 | 근무 유형 쓰기 = `scWrite` → 서버 토스트 조각 그대로 `#day-toasts`(JS 글자 없음) · 실패면 입력 행 그대로. 해피콜 설정 쓰기도 같은 `scWrite`. 확인만 — 코드 변경 없음 | — |
| D4 | `hcsSave` = `scWrite` 실패(null)면 `location.reload()` 안 함 → 모달 그대로 + 서버 토스트(boot.js 토스트 관찰자 → `raiseToasts` 로 dialog 위 top layer). 확인만 — 코드 변경 없음 | — |
| 생성물 | build-js · build-css | `static/day.js`(608.0KB) · `static/day.css`(261.3KB) |
| 시험 | 기본 행 스위치 `disabled` · 일반 행은 없음 · 행 JSON `"default": True` · 템플릿 글자 자리 두 개 | `backend/tests/day/web/test_schedule_screen.py` |

## 검증(직렬 · 1회씩)

| 명령 | 결과 |
|---|---|
| `scripts/test.sh --pure backend/tests/day/web + test_screen_copy + test_web_rules` | **591 passed** |
| `npm --prefix scripts/frontend run check` | 통과 · node **285/285**(prettier 1회 고침 뒤) |
| 정적 렌더(시험 가짜 데이터 앱 · 쓰기 = backend 새 예외 그대로 던짐 → 실제 web_errors 처리기 · scratchpad · 커밋 안 함) | 기본 5줄(종일 · 오전 반차 · 오후 반차 · 휴무 · 휴가) 스위치 disabled · 복지 반차 · 대체 휴무 enabled / 기본 [수정]: 이름 상자 숨김 · 이름 글자 「오전 반차」 · 구분 combobox 숨김 · 구분 글자 「오전 반차」 · 시각 combobox 보임 · [저장] 켜짐 / 저장 422 → 토스트 「기본 근무 유형은 바꿀 수 없습니다」 · 입력 행 그대로 / 일반 [수정] = 입력 상자 · combobox 그대로 / [등록] 같은 이름 409 → 「같은 이름의 근무 유형이 있습니다」 · 입력 행 그대로 / 해피콜 설정 모달 저장 409 → 「같은 이름의 해피콜/리마인드가 있습니다」 · 모달 열린 채 · 토스트가 어두운 배경 위 · 두 번째 저장도 동작(토스트 한 장 — 같은 글자 합침) |

스크린샷 `qa-shots/`: `fb3-D1-work-settings.png` · `fb3-D1-default-edit.png` · `fb3-D1-normal-edit.png` · `fb3-D3-work-locked-toast.png` · `fb3-D3-work-name-taken-toast.png` · `fb3-D4-happycall-409-toast.png`

## 주의 · 코디 확인
1. **토스트 글자 = backend 작업 중 값**: 지금 트리 `board_messages.py` 는 「~습니다」 꼴(계약 제안은 「~어요」). 화면은 서버 글자를 그대로 보이므로 backend 고침 12 최종 글자를 따른다 — frontend 쪽 할 일 없음.
2. **비활성 스위치 꼴**: `day-switch` 에 disabled 전용 스타일이 day.css 에 없어 기본 유형 스위치는 켜진 스위치와 똑같이 보인다(누르면 아무 일 없음). 새 색 금지라 손대지 않음 — 흐림 표시가 필요하면 시안 · 사용자 결정 필요.
3. 실물(11440)은 backend 고침 12 + 0050 재적용 뒤 QA 몫(`isDefault` 다섯 줄 true 가 들어가야 잠금이 보임).
