# code 1 — backend ↔ 웹 계약(코디 확정 12-01 · frontend 제안 그대로)

① 예약 상세 쓰기 서비스 outcome(Mapping)에 키 `write_status`(`pending` | `unknown` | `confirmed` | `failed`) 추가 → 라우터가 HX-Trigger `day:res-queued` 에 `writeStatus` 로 실음(`confirmed` 면 화면이 바로 풂). 6초 안 실패 = 도메인 예외(코드 `kos_rejected` · `staff_login_required` · `blocked` · 409 `conflict`) → 기존 `X-Day-Error` 토스트. 현황판 · 사진 · 공지 쓰기도 같은 꼴(서비스 결과에 `write_status` · 6초 안 실패 = 도메인 예외).
② SSE: backend 가 채널에 `kind='write_settled'` `{visitId, writeId, action, status}` 를 **6초 뒤 끝난 쓰기**에 publish(`write_confirmed` 대체 — backend 는 `write_settled` 만 보냄). 6초 뒤 실패 토스트는 `kind='kos_failed'` 그대로(다시 시도 버튼만 뺌). 웹 SSE 라우터(board_streams · reservations_streams)는 `write_settled` 를 전달 · day.js 는 `write_confirmed` · `write_settled` 둘 다 받음(전환 기간).
③ 없애는 웹 경로(라우터 = frontend · 서비스 함수 = backend): `POST /reservations/visits/{id}/retry` · `/reservations/retry` · `/reservations/requests/{id}/retry` · `/board/visits/{id}/photos/{pid}/kos-retry`. 앱 `/api` 의 같은 뜻 경로(여권 `kos-retry` 등)는 backend 가 api 라우터에서 없앰.
④ 사진 탭 뷰의 `kos_synced` · `kos_error` 칸은 안 씀(「KOS 미반영」 표시 없앰). 사진 6초 안 실패 = 예외(`X-Day-Error`) · 토스트 글자 = 기존 C27 「KOS 반영에 실패했습니다」 재사용.
