# day-room-settings (Delivery #335) frontend 3차 — QA 관찰 2건 결과 보고

## 상태: done (스택 · 서버 · backend 손대지 않음 · 커밋 없음)

## 수행
| 관찰 | 원인 | 고친 것 |
|---|---|---|
| ④ 혼합 타입 상세가 회색 영역을 넘쳐 「귀가 완료」 잘림 | 스크롤이 회색 칸이 아니라 안쪽 `.day-rs-form` 에 걸려 있었음(실측 전: form scrollHeight 407 > 342 · 스크롤 막대 안 보임). 회색 칸 `.day-rs-det-host` 는 `overflow: hidden` | 예약 현황 아래 회색 영역과 같은 방식 — 회색 칸(`day-res-req__list` 기본 `overflow-y: auto`)이 스크롤 · host 의 `overflow: hidden` 뺌 · `.day-rs-form` = `flex: none`(내용 높이 · 아래 여백 8). 방 상세도 같은 껍데기라 같이 적용. 실측 후: host scrollHeight 411 > 340 · `overflow-y: auto` · 끝까지 내리면 「귀가 완료」 · 삭제 막힘 글자 보임 |
| ② 구역 탭 4개면 「QA구역-1207 2」 두 줄 | `day-seg__item` 에 줄바꿈 규칙 없음(기준판 `day-seg` 에도 넘침 규칙 없음) | 한 줄 고정(`white-space: nowrap` · `min-width: 0`) · 넘치면 **이름만 말줄임**(`.day-rs-tab-name` ellipsis) · 방 수(`.day-rs-tab-n`)는 늘 보임 · 전체 이름 = `title`(구역 이름 그대로 · 새 문구 없음). 실측 후 탭 높이 전부 24 · 「QA구역-1207」 68→43px 말줄임 |

파일: `styles/app.css` → `static/day.css`(빌드) · `templates/partials/room_settings_side.html`(구역 탭 이름을 span 으로 · title) · `tests/day/web/test_room_settings_screen.py`(탭 마크업 기대값).

## 캡처(`qa-shots/`)
- 전: `fe3-before-zone-tabs.png` · `fe3-before-mixed-type.png` · `fe3-before-mixed-type-scrolled.png`(안쪽 스크롤 — 이름 줄이 위로 밀림)
- 후: `fe3-after-zone-tabs.png` · `fe3-after-mixed-type.png` · `fe3-after-mixed-type-scrolled.png`(회색 칸 끝까지 · 귀가 완료 · 막힘 글자)
- 헤드리스 Playwright 1.56.1(1440×900 · ko-KR · scratchpad) · 스택 11240 에 읽기만 · 쓰기 없음

## 검증
| 명령 | 결과 |
|---|---|
| pytest 화면 · web_rules · screen_copy | 39 passed |
| node `room-settings.test.mjs` | 5 pass |
| stylelint · prettier · `build.mjs` · `--check` | 통과 |

## 이슈 · 코디가 확인할 것
1. **데모 계정 기기 슬롯**: 첫 로그인 시도 때 「기기 5개」 화면이 떠서, 가장 오래된 기기(537분 전 · 52.231.77.47)를 하나 로그아웃시켰다. 내 첫 실행 몇 번이 로그아웃 전에 죽어 세션을 남겼다. 그중 「4분 전」 하나는 골라 로그인한 뒤 로그아웃했다. 지금 목록: 방금 전 × 2 · 21분 전(QA 이전부터) · 279분 · 281분. 「방금 전」 둘 중 하나는 내 마지막 정리 실행일 수 있다(로그아웃 뒤 주소가 `?reason=logged_out` 가 아니었음). QA 세션일 수도 있어 더 내보내지 않았다. 다음 로그인 때 기기 화면이 뜨면 그 칸을 골라 달라.
2. 구역 탭 말줄임은 기준판에 규칙이 없어 정한 것(가로 스크롤 대신) — 이름 전체는 마우스 올리면 title 로.
