# day-room-board 2판 frontend — 코드 검수 W1 결과 보고

## 상태: done (스택 · 서버 · backend 파일 안 건드림 · 커밋 없음)

## 수행
| 파일 | 무엇 |
|---|---|
| `backend/day/routers/hospital_board.py` `_render` | `service.page` + `service.room_detail` 두 번 → **`service.page_with_detail(session, current, zone, room, now)` 한 번**(backend 가 더한 함수 · 판정 한 번 · 없는 방 404 그대로). 화면 · 상세 · 자리 비움/복귀 뒤 다시 그림 · SSE 다시 받기 모두 이 길 하나 |
| `backend/tests/day/web/test_hospital_board_screen.py` | 가짜 서비스를 `page_with_detail` 로 바꿈 · `page` · `room_detail` 을 부르면 실패하게 막음 · 상세 열린 화면 = 판정 1회(`Fake.reads == 1`) 확인 · 줄 길이 1곳 |

## 검증
| 명령 | 결과 |
|---|---|
| pytest `test_hospital_board_screen` · `test_role_structure` · `test_web_rules` | 43 passed |
| ruff check · format · mypy(만진 파일) | 통과 |

- 상세 열림 = 닫힘 쿼리 수 infra 시험은 DB 시험이라 backend 몫(be §6).
