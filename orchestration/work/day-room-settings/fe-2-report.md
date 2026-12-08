# day-room-settings (Delivery #335) frontend 2차 — 코드 검수 W1 결과 보고

## 상태: done

## 수행
| 파일 | 무엇 |
|---|---|
| `backend/day/static/day.js` | 도면 끌어 놓기 끝 `endDrag` → `rsEndDrag`(G9 의 `endDrag` 와 이름 겹침 없앰 · 시험이 뽑아 쓰게). 저장을 `guard(() => write("place", …), () => clearDrag(d))` 로 감쌈 — 옮기기 · 크기 · 칩 놓기 모두. 상세에 저장 안 한 값(새 방 · 새 타입 포함)이 있으면 「저장하지 않은 내용을 버릴까요?」 · [닫기](Esc 포함 — close 처리가 cancel 을 부름) = 미리보기 지우고 안 보냄 · [버리기] = 놓기 저장 |
| `scripts/frontend/tests/room-settings.test.mjs` | 시험 1 추가: 상세 값 있음 → 확인 창 · 안 보냄 · [닫기] = clearDrag · 안 보냄 / 칩 놓기 [버리기] = place 보냄 / 값 없음 = 바로 보냄 |

스택 · 서버 · backend 파일 안 건드림. 커밋 없음.

## 검증
| 명령 | 결과 |
|---|---|
| `node --test tests/room-settings.test.mjs` | 5 pass |
| `node --test tests/staff-settings.test.mjs` | 3 pass |
| eslint(day.js · 새 시험) · prettier --check · `build.mjs --check` | 통과(CSS 변경 없음) |
| pytest 화면 · web_rules · screen_copy | 39 passed |

fe-1 「이슈」 1 · 2 는 이로써 같은 규칙(순서 끌기 · 도면 끌기 모두 확인)으로 맞춰짐.
