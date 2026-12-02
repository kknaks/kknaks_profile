# [backend] code 고침 1 — code-1-be-report 「미결」 닫기 + 데모 실물

같은 워크트리 · 같은 규칙(`code-1-instructions.md` · 네 브리프 §5 · §8 · §9). **reviewer 가 지금 코드를 읽기 전용으로 검수 중이다** — 너의 변경과 겹쳐도 상관없다(검수 지적은 나중에 따로 온다).

닫을 것(`code-1-be-report.md` 「미결 · 주의점」 번호):
1. **방 배정 연쇄 12건** — 테스트 가짜에 예약 상세(`fetch_ext_visit`)를 판 상태에 맞게 만들어 새 확인 경로(`write_confirm._read_visit`)로 시험해라. 옛 기대(연쇄 안 detail 확인 · DAY 먼저 방 상태 · sent)를 새 원칙(§2.2 · 2.2.6 「방 배정」 잇기)으로 바꾸되, **제품 코드 결함이면 제품을 고쳐라**(테스트를 약화하지 마라). 12건 0.
3. **시스템 자동 조작도 원칙 ④** — 방 배정 자동 완료 · `kos_calls` auto_start · `follow_room_assign` 도 DAY 값 = `confirmed` 때(계정만 시스템 · SPEC 000 §2.2.2 · 002 규칙 41). 바꿀 수 없는 이유가 있으면 멈추고 `[질문]`.
4. **A6 연결 없는 병원 예약 상세 = DAY 만**(큐 없음 · 바로 confirmed · 같은 응답 모양 · SPEC 000 §2.2.0).
5. **6초 뒤 실패한 사진 · 펜차트 쓰기의 저장소 파일도 지움**(6초 안과 같게 · 실패 마무리에서).
9. **「방 배정 이름 없음」 거절**은 `conflict`(= 반영 대기 뜻) 말고 기존에 쓰던 다른 코드로 — 옛 공용 토스트 「요청이 올바르지 않습니다」가 다시 나오게(새 글자 짓지 말 것 · 웹 `routers/board_messages.py` 는 frontend 몫이라 필요하면 `[질문]`).
그리고:
- **KOS 데모 실물 e2e**(`code-1-instructions.md` §4 그대로 — A 쓰기 종류별 1회 · B ext 상담 메모 → KOS 상담 카드 「상담 메모」 칸(첫 상담) · C 펜차트 업로드 · 삭제) + **OQ-W-11 · OQ-W-15 · P8** 데모 확인. 시스템 계정 `local` 표시 · **끝나면 해제** · 데모 테스트 고객만. 결과 표(동작 · KOS 응답 · 다시 읽기 결과 · DAY 상태).
- 미결 6 · 7 · 8 은 그대로 두되 report 에 남김.

검증: 바꾼 테스트만 + 전체 한 번(`scripts/test.sh backend/tests` — 실패 0 목표). 보고 `work/day-write-transaction/code-fix-1-be-report.md`. 완료 보고 두 채널(subject 「backend 완료: code 고침 1」).
