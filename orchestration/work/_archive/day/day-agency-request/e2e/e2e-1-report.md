# e2e 1 — 로컬 · KOS 데모 지점 · 헤드리스(2026-11-28 · 코디)

스택: 코드 워크트리 `CENTURION_DAY/day-agency-request`(미커밋 · 검수 1 고침 반영) · `DAY_ENV_FILE=~/git/CENTURION_DAY/deploy/local.env` · `--kos-demo` · :11040 · migration 0033 · 데모 에이전시 `demo-agency`(채널 본사_대만). 브라우저 = Playwright 1.65 + 캐시 chrome-headless-shell 1248.

| # | 흐름 | 결과 | 증거 |
|---|---|---|---|
| 1 | API: A1 토큰 · A7 직원(칸 3개 · 원장/상담사만) · E7 · A4 · A3 · E1 · A5 · A6 · 토큰 → `/customers/lookup` | 전부 기대대로(401 포함) | 콘솔 |
| 2 | 에이전시 화면 로그인 → 요청 현황 | 카드 · 요청 일시 | `02-after-login.png` |
| 3 | 폼에 `010-…`(사람이 치는 꼴) | A3 · E1 **400 `body.phone.number`** → 화면 「보내지 못했어요 …」 — **사용자 dev 버그와 같은 뿌리** | `05-sent.png` |
| 4 | 폼에 `1055550001` · 판정 · 시간 표 · 원장 고르기 · 보내기 | 판정 「초진」 · 202 · 현황에 카드 | `04b-form-filled.png` · `06-sent-ok.png` |
| 5 | 병원 웹 로그인(데모 직원) → 예약 현황 → 예약 요청 | 목록 보낸 쪽 「데모 에이전시」 · 창(초진 · 2열 시간 표 · 스레드) | `h-02-board.png` · `h-03-window.png` |
| 6 | 병원 [예약 생성] → KOS `create-visitor` + `reserve` | **성공** · 스레드 확정 · 「예약 생성됨」 | `h-05-after-create.png` |
| 7 | 에이전시: 현황에서 빠짐 · 요청 목록 「확정 · 방문 전」 · 모달 스레드 「예약 생성됨」 | 기대대로 | `a-07-list.png` · `a-08-modal.png` |
| 8 | 에이전시 E2 cancel → 병원 [예약 취소] | 스레드 취소됨 · 반영 줄 create · cancel · 예약 카드 취소선 | `h-06-cancel.png` |
| 9 | 정리: 다른 시험 요청 철회(closed) · 로그아웃 → 토큰 401 | 기대대로 | 콘솔 |

남은 것: 연락처 변환(BE normalize_phone · FE 입력 칸 묶음) 뒤 3번 다시 · 수납 뒤 시술 금액(데모 지점 수납 없음 — 실물 금액은 확인 못 함) · 사용자 화면 확인.

## e2e 1-b — 연락처 변환 뒤(2026-11-28 · 스택 재시작 · check.sh 전체 통과 `20261128-201744-55800`)

| # | 흐름 | 결과 | 증거 |
|---|---|---|---|
| 10 | 에이전시 폼에 `010-5555-0003` 을 사람처럼 침 | 보이는 값 `010-5555-0003` · 국가번호 886 으로 바꾸면 다시 묶음 · 보낼 때 숫자만 `01055550003` · A3 판정 「초진」 · E1 202 | `a-09-phone-format.png` |
| 11 | 병원 [예약 생성] | KOS `create-visitor` 본문 `{countryCode 82, phoneNumber 1055550003}` → **confirmed** · 스레드 확정 | `h-08-after-create3.png` |
| 12 | 정리 | 에이전시 취소 요청 → 병원 [예약 취소] → 취소됨 | `h-09-cancel3.png` |

주의: 이 과정에서 코디 콘솔 출력에 로컬 데모 계정 비밀번호가 한 번 찍혔다 → 비밀번호 새로 · 세션 전부 폐기(로컬 DB · `~/.config/day/agency-demo-local.local.txt` 만).
