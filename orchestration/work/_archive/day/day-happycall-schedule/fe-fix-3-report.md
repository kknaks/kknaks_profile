# day-happycall-schedule — frontend 고침 3(설정 모달 진료항목 표 「기기」 칸) 결과 보고

## 상태: done(커밋 없음 · 백엔드 파일 0 · 새 글자 0)

- 워커: day frontend · task_f4724beefbeb · 2026-12-12 · 근거 `qa-shots/H1-modal-selected-items.png`(BBL / HER / O)

## 쓰는 곳(grep)
- 표 `.hcs-items` = `templates/happycall_settings.html:56` 하나 · 행 그리기 `js/happycall-settings.js` `hcsRenderItems` 하나. 등록 · 수정 모달은 같은 `#hcs-modal` · 같은 표라 한 번 고치면 둘 다. 다른 화면 사용 0.

## 원인
- 시안 `manage-happycall.css:54-59` 그대로 옮긴 폭(기기 8% ≈ 30px 글자 자리) + `overflow-wrap: anywhere`. 시안 데이터는 기기 값이 전부 빈 값(`device: ""`)이라 시안에선 드러나지 않았다 — 실데이터 「BBL HERO」에서 글자 단위로 꺾임.

## 처분
| 파일 | 바꿈 |
|---|---|
| `styles/happycall.css` | 칸 폭 다시 나눔: 표기명 34→30% · 시술 22→20% · 기기 8→15% · 약물 14→13% · 용량 = 나머지(≈104px · 머리 「용량 및 단위」 한 줄). 시술 · 기기 · 약물 · 용량 칸(`td:nth-child(n + 3)`) = 한 줄 `nowrap` + `ellipsis`(넘치면 말줄임). 표기명 칸은 시안대로 두 줄(이름 + 코드) 그대로 |
| `js/happycall-settings.js` | `hcsCell` — 값 있는 칸에 `title` = 온 값(말줄임 때 전체 보기). 빈 칸 「—」 그대로 |
| 생성물 | build-js · build-css → `static/day.js` · `static/day.css` |

## 검증(직렬)
| 명령 | 결과 |
|---|---|
| build-js · build-css | 통과 |
| 로컬 스택 11440 · 헤드리스 Chromium 1440×900 | `qa-shots/H1-modal-fix3.png` — 등록 모달 · 선택 · 「BBL」 · BBL HERO 체크 · [선택] 보기: 기기 「BBL HERO」 한 줄 · 행 높이 54px(전 칸 같음 · 넘침 0) |
| `npm --prefix scripts/frontend run check` | 통과 · node 285/285(개수 확인으로 한 번 더 돌림 — 2회) |
| `scripts/test.sh --pure backend/tests/day/web + test_screen_copy + test_web_rules` | **579 passed** |

## 실물에서 한 것(기록)
- DAY 로그인(`dev-login.local.json` · 값 출력 없음) → 5기기 한도 창에서 **가장 오래된 세션(790분 전) 하나 로그아웃** → 끝에 [로그아웃](`/login?reason=logged_out`). 모달은 [저장] 안 함 — 만든 것 · 바꾼 것 0.

## 주의
- 아주 긴 기기 · 약물 이름은 말줄임 + 마우스 올리면 title 로 전체. 시안과 다른 점 = 폭 비율 · 시술~용량 칸 한 줄(시안은 줄바꿈 · 시안 데이터엔 기기 값이 없어 비교 불가).
- 스크린샷 스크립트는 scratchpad(커밋 안 함).
