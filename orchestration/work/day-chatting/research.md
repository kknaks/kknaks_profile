# day-chatting 조사 — 채팅 웹 확장 · 문진 QR 현황 (읽기 전용)

- 작성: researcher 워커 · 2026-12-09
- 코드 기준: CENTURION_DAY **`2cc43a30`**(브리프 기준 sha). `git fetch origin dev` 결과 origin/dev 는 이미 `4a507d0c`(#351 고객 차트)로 앞서 있다 — `2cc43a30..4a507d0c` 에서 이 조사 범위(채팅 · 문진 · SSE · 메뉴 · 셸) 파일 중 바뀐 것은 `backend/day/static/day.js` 하나이고, 바뀐 hunk 는 고객 차트 쪽(7041 ~ 7460 근처)이라 채팅 · 문진 코드와 겹치지 않는다(`git diff 2cc43a30 origin/dev -- backend/day/static/day.js`). 아래 줄 번호는 전부 `2cc43a30` 기준.
- 스펙 기준: mediness-mediness `origin/main` **`667bc495`** `products/day/20-spec/*`. 아래 `SPEC-004:330` 같은 표기는 그 파일의 줄 번호.
- 디자인 기준판: profile `reference/2026-12-03-day-design/`(dev `d3a54894` 에서 뜸).
- KOS 공개 API 문서: ax-clinic-project `origin/main:para/archive/inbox_archive/2026-09-18-kos-openapi.yaml`(day.json `repos.reference_kos.notes` 가 가리키는 원본 사본).
- 표기: `B/` = CENTURION_DAY `2cc43a30:backend/day/` · `A/` = `2cc43a30:app/lib/` · 「확인 안 됨」 = 코드 · 문서로 확인하지 못함(서버 · 앱을 띄우지 않았다).

---

## A. 채팅

### A1. 앱 채팅 기능 전수표

앱 채팅 = `A/chat/**`(화면 9 · 상태 · API · 스트림). 원천 = cc-prototype `77173cf8` 채팅을 옮긴 것(각 파일 1줄 주석). 「스펙 절」 = SPEC-004 §2 UX Contract.

| # | 화면 | 기능 | 앱 파일:줄 | 쓰는 API(#= SPEC-004 §3 번호) | 스펙 절 |
|---|---|---|---|---|---|
| 1 | 방 목록 | 방 목록 · 안 읽음 · 미리보기 · [새 대화] · 아이패드 두 칸(목록 360 + 대화) | `A/chat/screens/chat_list_screen.dart:1-3 · 33` | #2 `GET /rooms` | U-1 |
| 2 | 셸 탭 | 「채팅」 탭 빨간 배지 = 서버 `unreadRooms`(99+) | `A/ui/shell.dart:417-430` · `A/chat/chat_state.dart:194 · 298-299 · 402` | #2 · #15 응답 · `chat_read` 이벤트 | U-1 |
| 3 | 새 대화 | 사람 검색(초성) · 1명 = 1:1(같은 상대면 기존 방) · 2명 이상 = 그룹 + 이름(선택) · 나 포함 20명 | `A/chat/screens/chat_new_screen.dart:2-5 · 58 · 92 · 96` · `A/chat/chat_search.dart:1-4` | #1 `GET /people` · #3 `POST /rooms/direct` · #4 `POST /rooms` | U-3 |
| 4 | 초대 | 그룹 = 멤버 더하기 · 1:1 = 새 그룹 만들기 · 이미 참여 중 흐림 | `chat_new_screen.dart:4-5 · 92-94` | #5 `POST /rooms/{id}/members` · #4 | U-3 |
| 5 | 대화 | 말풍선 · 날짜 구분선 · 시스템 줄 · 그룹 보낸 사람 · 위로 더 읽기 | `A/chat/screens/chat_room_screen.dart:1-4 · 114` · `chat_state.dart:419 · 449` | #9 `GET /rooms/{id}/messages`(`beforeSeq` · `since`) | U-2 |
| 6 | 대화 | 글 보내기 · 보내는 중 · 실패 · [다시 보내기](`clientId` 멱등) | `chat_room_screen.dart:142 · 465` · `chat_state.dart:885` | #11 `POST /rooms/{id}/messages` | U-2 |
| 7 | 대화 | 읽음 보고(방마다 1초 묶음) | `chat_state.dart:563 · 579` | #15 `POST /rooms/{id}/read {seq}` | U-2 |
| 8 | 대화 | 메시지별 안 읽은 사람 수(카톡식 · 앱이 셈) | `chat_room_screen.dart:280` · `chat_state.dart:657` | #2 `members[].lastReadSeq` · `chat_member_read` | U-2(개정 ④) |
| 9 | 대화 | 링크 열기 = 기기 브라우저(토큰 · 쿠키 안 붙임) | `chat_room_screen.dart:912` · `A/chat/chat_link.dart:1-11` | — | U-2 |
| 10 | 길게 누르기 | 복사 · 선택 복사 · 공유(=전달) · 수정 · 삭제 | `chat_room_screen.dart:551-552 · 561 · 594 · 782-803` | #12 `PATCH /messages/{id}` · #13 `DELETE /messages/{id}` | U-4 |
| 11 | 전달 시트 | 대화방 / 직원 · 검색(초성) · 최대 10곳 | `A/chat/screens/chat_forward_sheet.dart:2-5 · 84 · 150` | #1 · #14 `POST /messages/{id}/forward` | U-5 |
| 12 | [+] 첨부 시트 | 최근 사진 줄 · 카메라 칸 · 여러 개(최대 10) · 3분 넘는 동영상 흐림 · 제한 접근 [더 고르기] | `A/chat/screens/chat_attach_sheet.dart:1-5` · `A/chat/photo_pick.dart` · `A/chat/video_pick.dart` | — | U-6 |
| 13 | 대화 | 사진 보내기(JPEG 재인코딩) · 동영상 보내기(MP4 + 썸네일) · 여러 개 보내기 | `chat_room_screen.dart:172 · 184` · `chat_state.dart:784 · 875-885` | #16 `POST /photos` · #18 `POST /videos` → #11 | U-6 |
| 14 | 크게 보기 | 사진 검정 전체 화면 · [닫기] · 저장 · 공유 · 확대 없음 | `A/chat/screens/chat_photo_screen.dart:1-3` | #17 `GET /photos/{id}` | U-6 |
| 15 | 재생 | 동영상 전체 화면 · Range 로 끊어 받음 · 디스크 캐시 없음 | `A/chat/screens/chat_video_screen.dart:1-5` | #19 `GET /videos/{id}` · #20 썸네일 | U-6 |
| 16 | 방 정보 | 알림 끄기 Toggle | `A/chat/screens/chat_info_screen.dart:47` · `chat_state.dart:1005` | #8 `PUT /rooms/{id}/mute` | U-7 |
| 17 | 방 정보 | 그룹 이름 바꾸기(참여자 누구나) | `chat_info_screen.dart:3 · 211` · `chat_state.dart:987` | #22 `PUT /rooms/{id}/title` | U-7(개정 ②) |
| 18 | 방 정보 | 참여자 목록 · [+ 초대] · [나가기] · 1:1 [목록에서 숨기기] | `chat_info_screen.dart:2-5 · 60 · 72 · 77` | #6 `POST /rooms/{id}/leave` · #7 `POST /rooms/{id}/hide` | U-7 |
| 19 | 모아보기 | 사진 · 동영상 격자 3열 · 60개씩 | `A/chat/screens/chat_media_screen.dart:1-5 · 71` | #10 `GET /rooms/{id}/attachments` | U-7 |
| 20 | 앱 안 배너 | 실시간 이벤트 · 앞에서 받은 푸시 → 4초 배너 · [보기] = 그 방 | `chat_state.dart:740-762` · `A/app.dart:248` · `A/chat/chat_kit.dart:227` | 스트림 | U-8 |
| 21 | 푸시 | 채팅 푸시(kind `chat`) 받기 · 누르면 그 방 | `A/state/push_coordinator.dart:219 · 262` | (서버 → APNs/FCM) | U-8 · §3 「채팅 푸시」 |
| 22 | 설정 탭 | 「채팅」 전체 알림 스위치 | `A/notify/notification_model.dart:21-26` | `GET/PUT /api/me/notification-settings`(SPEC-005) | SPEC-005 U-3 |
| 23 | 실시간 | 채팅 전용 SSE · 끊기면 3→6→…30초 · 45초 무응답 끊김 · 연결마다 목록 · `since` 로 메움 | `A/chat/chat_stream.dart:1-31` · `chat_state.dart:361` · `A/data/event_stream.dart` · `A/data/sse_transport.dart` | #21 `GET /api/chat/stream` | §3 「실시간」 |

없는 것(사실):

- **메시지 본문 검색 없음** — 검색은 사람 · 방 이름(초성)만(`A/chat/chat_search.dart:2`). 서버에도 검색 경로 없음(A2 표 25개 중 없음).
- **환자 · 방문 연결 없음** — `A/chat/**` 에서 `customer|visit|patient|고객|환자|방문` grep 0건. 서버 채팅 모델 · 스키마에도 고객 · 방문 칸 없음(SPEC-004 §1 「뺌」 · `B/models/chat.py`).
- 강퇴 · 이모지 버튼 · 동영상 내려받기 · 사진 저장 없음(SPEC-004 §1 「뺌」 표 :86).
- 스크린샷(가리키기만): `app/store/0.1.0/screenshots/iphone/03-chat.png` · `app/store/0.1.0/screenshots/ipad/03-chat.png` · 캡처 시험 `app/test/capture/chat_capture_test.dart`.

### A2. API · 실시간 표

라우터: `B/routers/api/chat.py`(prefix `/api/chat`) + `B/routers/api/chat_attachments.py`(chat.py:594 에서 같은 prefix 로 include). 인증 의존성 정의 = `B/session.py:104-127`.

- `current_session`(session.py:104-112): **Bearer 가 있으면 Bearer, 없으면 쿠키 `day_session`** — 둘 다 같은 `login_session` 행.
- `writable_session`(session.py:115-127): 쿠키 세션이면 **CSRF 검사**(`X-CSRF-Token` 헤더 · urlencoded form 일 때만 `csrf_token` 칸). Bearer 는 CSRF 없음.
- 채팅 권한 = 세션 병원의 활성 직원(`B/services/chat_access.py:14-45` — 시스템 계정 · 비활성 · 삭제 = 403). `job_role_permission` 키를 보지 않는다(SPEC-004 §3 「권한 · 격리」:318).
- 오류 = 공용 `{detail, code, field}` · 형식 오류 400 `invalid_request`(chat.py:5-8).

| # | 메서드 · 경로 | 코드 줄 | 인증 | 응답 스키마 | 웹(쿠키)이 그대로 쓰나 |
|---|---|---|---|---|---|
| 1 | `GET /api/chat/people` | chat.py:134 | current | `PeopleResponse` | 됨(쿠키 · 같은 출처) |
| 2 | `GET /api/chat/rooms` | chat.py:147 | current | `RoomsResponse` | 됨 |
| 3 | `POST /api/chat/rooms/direct` | chat.py:160 | writable | `RoomResponse` | 됨 — `X-CSRF-Token` 헤더 필요 |
| 4 | `POST /api/chat/rooms` | chat.py:176 | writable | `RoomResponse` | 됨 — CSRF |
| 5 | `POST /api/chat/rooms/{room_id}/members` | chat.py:194 | writable | `RoomResponse` | 됨 — CSRF |
| 6 | `POST /api/chat/rooms/{room_id}/leave` | chat.py:214 | writable | `OkResponse` | 됨 — CSRF |
| 7 | `POST /api/chat/rooms/{room_id}/hide` | chat.py:231 | writable | `OkResponse` | 됨 — CSRF |
| 8 | `PUT /api/chat/rooms/{room_id}/mute` | chat.py:248 | writable | `MuteResponse` | 됨 — CSRF |
| 22 | `PUT /api/chat/rooms/{room_id}/title` | chat.py:266 | writable | `RoomResponse` | 됨 — CSRF |
| 9 | `GET /api/chat/rooms/{room_id}/messages` | chat.py:287 | current | `MessagePageResponse` | 됨 |
| 10 | `GET /api/chat/rooms/{room_id}/attachments` | chat.py:317 | current | `MessagePageResponse` | 됨 |
| 11 | `POST /api/chat/rooms/{room_id}/messages` | chat.py:340 | writable | `MessageResponse` | 됨 — CSRF |
| 12 | `PATCH /api/chat/messages/{message_id}` | chat.py:368 | writable | `MessageResponse` | 됨 — CSRF |
| 13 | `DELETE /api/chat/messages/{message_id}` | chat.py:386 | writable | `OkResponse` | 됨 — CSRF |
| 14 | `POST /api/chat/messages/{message_id}/forward` | chat.py:403 | writable | `ForwardResponse` | 됨 — CSRF |
| 15 | `POST /api/chat/rooms/{room_id}/read` | chat.py:422 | writable | `ReadResponse` | 됨 — CSRF |
| 16 | `POST /api/chat/photos`(multipart: roomId · photo · width · height) | chat.py:500 | writable | `PhotoUploadResponse` | 조건부 — ① CSRF 는 **헤더로만**(multipart 는 form 칸을 읽지 않음 · session.py:121-125) ② **JPEG 머리만** 받음(`B/services/chat_files.py:135-136`) ③ `width` · `height` 를 보내는 쪽이 재서 넣음 |
| 18 | `POST /api/chat/videos`(multipart: roomId · video · thumb · width · height · durationMs) | chat.py:524 | writable | `VideoUploadResponse` | 조건부 — 위 ①③ + **썸네일 JPEG 파일을 보내는 쪽이 만들어 함께 보냄**(chat_files.py:176-178) · MP4(`ftyp`)만 · ≤ 90MB · ≤ 180초 · ⚠ 앞단 본문 상한(아래 「막히는 것」) |
| 17 | `GET /api/chat/photos/{photo_id}` | chat_attachments.py:89 | current | 바이트 `image/jpeg` | 됨 — `<img src>` 같은 출처면 쿠키가 실림 · CSP `img-src 'self'` 안 |
| 17h | `HEAD /api/chat/photos/{photo_id}` | chat_attachments.py:95 | current | 머리 | 됨 |
| 19 | `GET /api/chat/videos/{video_id}`(Range 206 · 416) | chat_attachments.py:113 | current | 바이트 `video/mp4` | 됨 — `<video src>` 같은 출처 · CSP `default-src 'self'`(media-src 없음 → default) |
| 19h | `HEAD /api/chat/videos/{video_id}` | chat_attachments.py:119 | current | 머리 | 됨 |
| 20 | `GET /api/chat/videos/{video_id}/thumbnail` | chat_attachments.py:137 | current | 바이트 `image/jpeg` | 됨 |
| 20h | `HEAD /api/chat/videos/{video_id}/thumbnail` | chat_attachments.py:143 | current | 머리 | 됨 |
| 21 | `GET /api/chat/stream`(SSE) | chat.py:570 | current | `text/event-stream` · 이벤트 7종 + `session_expired` | 됨(브라우저 `EventSource` 는 같은 출처 쿠키를 싣는다) — 연결 수는 아래 |

**대조(검증 §8)**: `routers/api/chat*.py` 라우트 데코레이터 = chat.py **19** + chat_attachments.py **6** = **25**(`grep -c "^@router\."`). 위 표 행 = **25**. SPEC-004 §3 표(:332-355)는 **22**개(#1 ~ #22) — 차이 3 = 코드의 `HEAD` 세 개(#17h · #19h · #20h · 스펙 「첨부 열기 … HEAD」 문장은 chat.py:14-16 docstring 에만 있음). 경로 · 메서드는 스펙 22 와 코드 GET/POST/PUT/PATCH/DELETE 22 가 하나씩 맞는다.

실시간:

- 방식 = **SSE**(`B/routers/api/streams.py` 공통 본문). `retry: 3000` · 15초 `: ping` · 10초마다 · 이벤트마다 세션 · 활성 직원 재확인 → 죽으면 `session_expired` 한 번 · 수명 = 세션 만료와 1시간 중 이른 쪽(streams.py:1-8 · 23-25 · 46-89).
- 신호 경로 = api → Redis pub/sub(병원 · 계정 채널 `day:chat:<hospital>:<account>`) → SSE(`B/services/chat_events.py:1-17`). 연결 직후 아무것도 다시 보내지 않는다 — 받는 쪽이 `GET /rooms` · `since` 로 메운다(chat.py:21-31).
- 이벤트 7종: `chat_message` · `chat_message_edited` · `chat_message_deleted` · `chat_room` · `chat_room_removed` · `chat_read` · `chat_member_read`(SPEC-004 §3 「실시간」:437-450).
- 앞단 = Caddy `reverse_proxy … flush_interval -1`(`deploy/caddy/Caddyfile:3 · 27-30`).

**웹에서 막히는 것 · 조건**(줄마다 근거):

| 항목 | 사실 | 근거 |
|---|---|---|
| 인증 | 채팅 API 전부 쿠키 세션을 받는다(Bearer 우선 · 없으면 쿠키). 웹 쿠키로 채팅 API 를 부르는 **시험은 없다**(채팅 시험 `backend/tests/day/chat/*` 에 cookie · csrf 사용 0 — conftest 의 `csrf_token=` 은 세션 픽스처 값). | session.py:104-112 · `git grep cookie\|csrf 2cc43a30 -- 'backend/tests/*chat*'` |
| CSRF | 쿠키 세션 쓰기 = `X-CSRF-Token` 필수(없으면 403 `csrf_failed`). 웹 JS 가 fetch 로 쓸 때 토큰을 가져오는 선례 = `document.body` 의 `hx-headers` 를 읽음. | session.py:115-127 · `B/static/day.js:348` · `B/templates/base.html:23`(body `hx-headers`) |
| CORS | 해당 없음 — 같은 출처. 서버에 CORS 미들웨어 없음(`backend/runtime` · `backend/common` grep `CORSMiddleware` 0). | runtime/main.py:69-91 |
| CSP | `img-src 'self' data:` · `connect-src 'self'` · `script-src 'self'`(인라인 금지). **`blob:` 이 없다** → 브라우저에서 고른 파일을 `URL.createObjectURL` 로 미리 보이기는 CSP 에 막힌다(확인: 정책 글자 · 실제 브라우저 동작은 확인 안 됨). | `B/web.py:37-41 · 270` |
| 첨부 본문 상한(앞단) | Caddy `request_body` = 시술전후사진 두 경로만 100MiB, **그 밖 전부 6MiB**. `/api/chat/videos`(90MB 까지 받는 계약)도 6MiB 에 걸린다 — 앱 · 웹 공통. 운영에서 실제로 413 이 나는지는 **확인 안 됨**. SPEC-004 OQ-C4(「DAY 앞단 한도는 문서에 없음 · 배포 설정에서 확인」)가 이 자리. | `deploy/caddy/Caddyfile:4-24` · SPEC-004:645(OQ-C4) |
| SSE 연결 수 | 로그인한 웹 화면은 **모든 화면**에서 `/api/notifications/stream` 1개(base.html body `data-day-notify` → day.js:10997-11000) + 판 화면이면 판 스트림 1개(`/board/stream` · `/reservations/stream` · `/hospital-board/stream`). 채팅 스트림을 더하면 탭당 하나 늘어난다. HTTP/1.1 같은 주소 6개 한도 문제는 **열려 있음**(SPEC-006 OQ-R39 = SPEC-007 OQ-D26 · 화면 확인 B42). Caddyfile 에 프로토콜 설정 줄은 없다(Caddy 기본값으로 TLS 위 HTTP/2 를 쓰는지 운영 실측은 확인 안 됨). | base.html:23 · day.js:10997 · board.html:10 · hospital_board.html:7 · SPEC-006:890 · SPEC-007:1472 |
| 첨부 바이트 캐시 | 응답 `Cache-Control: no-store` · `Content-Disposition: inline` | chat_attachments.py:21-25 |

### A3. 웹에서 새로 필요한 것(근거 붙임 · 결정 아님)

1. **웹 세션으로 채팅 API 호출** — 서버 쪽 인증은 이미 열려 있다(A2 「인증」). 웹 쪽에 채팅 화면 · 클라이언트 코드가 없다: 웹 라우터 목록(`B/main.py:30-48` `web_routers`)에 채팅 없음 · `B/menu.py` `RAIL`(:23-30) · `TABS`(:31-35) 에 채팅 없음 · `day.js` 에 `chat` grep 0(채팅 관련 함수 없음 · 「chat」 단어 없음).
2. **웹 알림** — 지금 웹 OS 알림은 원장 호출 · 호출 취소 · 예약 요청만(`day.js:10925-10929` `NOTIFY_KIND`). 근거 문서: SPEC-005 §1 「뺌」 「웹 푸시(서비스워커) · 웹 알림 목록 · 웹 종 배지 · 웹 알림 설정 화면 · **원장 호출 밖의 웹 알림(채팅 등)** — 다음 스펙」(SPEC-005:99) · U-5 「채팅 · 그 밖 알림은 웹 OS 알림에 넣지 않는다」(SPEC-005:184). 채팅 푸시는 `notification` 행을 쓰지 않고 `push_log` 만(`B/services/chat_push.py:11`) — 웹 알림 스트림 `/api/notifications/stream` 에는 채팅 신호가 오지 않는다. 기기 등록(`device`)은 APNs/FCM 토큰 기준이라 브라우저는 대상이 아니다(SPEC-004 §3 「채팅 푸시」:456-472).
3. **안 읽음 배지** — 서버 값 = `GET /api/chat/rooms` 의 `unreadRooms` · 읽음 응답 · `chat_read` 이벤트(SPEC-004 #2 · #15 · 「실시간」). 웹 셸(레일 · 헤더)에 배지 자리 없음(base.html:28-37 · 레일 항목 = 아이콘 + 글자).
4. **첨부 업로드** — 서버는 JPEG 사진(머리 검사) · MP4 동영상 + **썸네일 JPEG** · `width` · `height` · `durationMs` 를 보내는 쪽이 정해 보내는 계약(chat.py:500-554 · chat_files.py:135-178). 앱은 기기 안에서 JPEG 재인코딩 · 동영상 변환 · 썸네일을 만든다(`A/chat/photo_pick.dart` · `video_pick.dart` · SPEC-004 §4 「동영상 변환 네이티브 채널」:543). 브라우저에서 같은 값을 만드는 코드는 없다. 앞단 6MiB 상한(A2).
5. **직원 권한 · 직무 규칙** — 채팅 규칙은 세션 · 활성 직원 기준이고 앱/웹 transport 를 구분하지 않는다(`B/services/chat_access.py` · `chat*.py` 에서 `transport|bearer|cookie` grep 0). 웹 화면 쪽은 화면마다 `require_permission`(session.py:130-141)을 거는데, 채팅은 권한 키가 없다(SPEC-004:318 「새 권한 키를 만들지 않는다」). → 웹 「채팅」 화면에 어떤 권한을 걸지는 문서에 없음.
6. **앱 전용 동작이 웹에서 바뀌는 자리** — 링크 열기(앱 = 기기 브라우저 · chat_link.dart), 크게 보기 · 재생(전체 화면), 길게 누르기 메뉴(터치), 「최근 사진」 줄 · 카메라 칸(사진 보관함 권한) — 웹 대응 계약 없음.
7. **채팅 전체 알림 스위치**(`notification_setting kind chat`) — 앱 배너 · 푸시만 끈다(SPEC-005:168). 웹 설정 화면 없음(SPEC-005:99 「웹 알림 설정 화면 — 다음 스펙」).

### A4. SPEC-004 · 003 의 「앱 전용」 문장(인용 · 절 번호)

- SPEC-004 제목 「직원 내부 채팅 **(앱 · 서버 계약)**」(:18).
- SPEC-004 첫 문단: 「DAY 직원 앱의 하단 메뉴 … 중 「채팅」 자리(DAY-SPEC-003 U-2)에 들어가는 같은 병원 직원 사이 1:1 · 그룹 채팅의 화면 · 동작 · 서버 HTTP / 실시간 / 첨부 / 푸시 계약을 정한다.」(:20)
- SPEC-004 §2 Placement: 「「채팅」 = DAY-SPEC-003 U-2 하단 3메뉴의 두 번째 자리(폰 아래 탭바 · 아이패드 왼쪽 레일 …)」(:97) — (SPEC-003 개정 ㉓ 뒤로는 4메뉴 중 셋째 · SPEC-003:329).
- SPEC-004 §3 API 계약: 「모든 경로 = 세션 `api_base_url` + 아래 path · `Authorization: Bearer <token>` · **CSRF 없음(DAY-SPEC-001 앱 규칙)**」(:330).
- SPEC-004 §3 첨부 열기: 「서버가 직접 바이트를 보낸다(**Bearer · 쿠키 · `?token=` 없음**)」(:431).
- SPEC-004 §3 실시간: 「방식 = DAY-SPEC-003 U-12 스트림과 같음: **Bearer 헤더(`?token=` 없음)** … 앱이 뒤로 가면 끊고 앞으로 오면 다시.」(:440).
- SPEC-004 §4 Frontend Implementation 「(Flutter · CENTURION_DAY `app/`)」: 「**통신**: 세션 `api_base_url` 로만 · Bearer 헤더만(쿠키 · `?token=` 없음) · 첨부 바이트도 같음」(:533 · :537).
- SPEC-004 §1 「뺌」: 「알림 목록 · 종 배지(채팅을 알림센터에 넣기) — 채팅 전체 알림 스위치 하나만 설정 탭에 둔다」(:83).
- SPEC-003 U-2: 「하단 메뉴 4개 … 「예약현황」 · 「시술현황」 · 「채팅」 · 「설정」 … 이 4개 밖의 메뉴(내원현황 등)를 더하지 않는다」(:329).
- SPEC-003 U-1 권한 없음: 「… 앱 셸(하단 3메뉴 · 공통 머리) · 「채팅」(DAY-SPEC-004 — `board` 권한과 묶지 않음) · 「설정」 진입은 그대로 둔다」(:325).
- SPEC-003 §4 인수 조건 화면 목록: 「셸(하단 ~~3메뉴~~ 4메뉴 / 아이패드 레일 …) · … 채팅 자리 · …」(:1196).
- SPEC-005 §1 「뺌」: 「웹 푸시 · 웹 알림 목록 · 웹 종 배지 · 웹 알림 설정 화면 · 원장 호출 밖의 웹 알림(채팅 등) — 다음 스펙(사용자 2026-11-17 F-4 「B 까지」)」(:99).
- SPEC-005 U-5: 「채팅 · 그 밖 알림은 웹 OS 알림에 넣지 않는다.」(:184).
- (반대 방향 문장) 코드 docstring 은 이미 「인증 = 세션(앱 Bearer · **웹 쿠키는 CSRF**)」이라고 적는다(`B/routers/api/chat.py:3-4`) — 스펙(:330 「Bearer · CSRF 없음」)과 문장이 다르다.
- 웹 채팅을 정한 스펙 문장: **없음**(`git grep 채팅 origin/main -- products/day` 중 「웹」이 같이 나온 줄은 위 SPEC-005 두 줄 · SPEC-002:189(「알림 · 푸시 · 채팅 …」 화면 계약 밖) · 사진 저장소 공유 언급뿐).

### A5. 웹 셸에서 채팅 자리 후보(기준판 사실만 · 고르지 않음)

기준판 셸 = `base.html` G1 CRM 셸(레일 46 · 헤더 44 · 둥근 main · base.html:25-27 주석). 아래는 「이미 있는 부품 중 채팅을 담을 수 있는 자리」의 나열이다.

| 후보 | 기준판에서 재사용하는 것 | 파일 · 클래스 | 메모(사실) |
|---|---|---|---|
| ① 레일 새 메뉴 | `day-rail` · `day-rail__item`(아이콘 16 + 글자 · `aria-current`) | `B/templates/base.html:28-36` · `B/menu.py:23-30`(`RAIL` 6개: 현황 · 예약 · 고객 · 시술 · 매출 · 설정) | 선례 = 기준판 `pages/manage/`(레일에 「관리」 한 칸을 더한 시안 · `pages/manage/README.md:3`). 레일 항목에 배지 표시 부품은 없음. |
| ② 헤더 탭 | `day-tabs` · `day-tab`(`aria-current`) | base.html:43-51 · menu.py:31-35(`TABS` = 현황 아래 3개) · 고객은 `CUSTOMER_TABS` | 탭은 레일 메뉴 「아래」 화면 묶음(menu.py:5). |
| ③ 헤더 오른쪽 도구 | `day-header__tools`(직원 이름 · 로그아웃 자리) · `header_tools` 블록 | base.html:52-71 | 화면마다 `{% block header_tools %}` 로 넣는 자리가 있음(:55). |
| ④ 오른쪽 패널 탭 | `<aside class="day-res-side">` · `day-res-side__tabs` · `day-tab` + `day-tab-panel`(`role=tab`) | 기준판 `pages/status/reservation-board/reservations.html`(탭 「공지 / 예약」 · 「원내 현황」) | 예약 현황 화면에만 있는 패널. 시술 현황은 `<aside class="day-inbox">`(인박스 탭 · `pages/status/procedure-board/board.html`). 직원 스케줄 시안도 `day-res-side` 를 재사용(manage README:3). |
| ⑤ 팝오버 · 메뉴 | `ui.popover` → `day-pop day-menu` · `day-menu__row`(`role=menuitem`) | 기준판 `res-detail-qr.html`(`day-res-dp__pop`) · `res-ctx.html` | 한 단계 팝오버 규칙(reservations_display.html:6). |
| ⑥ 모달 · 창 | `<dialog class="ms-modal day-modal …">` · `#modal-root` | base.html:78(`#modal-root`) · 기준판 `res-request-*.html`(`ms-modal day-modal day-rq`) | **대화 꼴 부품이 이미 있다**: 예약 요청 스레드 창의 댓글 줄 `day-rq-cmt` · `day-rq-cmt is-us`(우리 쪽) · `day-rq-cmt__who` · `day-rq-cmt__txt` · 시스템 줄 `day-rq-sys` · 입력 `day-textarea`(기준판 `res-request-requested.html`). |
| ⑦ 토스트 | `#day-toasts.day-toasts`(`popover=manual` · top layer) · `day-toast` | base.html:80 | 앱 「안 읽음 배너」에 해당하는 웹 부품 후보로 쓸 수 있는 자리(지금 용도 = 쓰기 결과 · KOS 실패). |
| ⑧ 화면 위 고정 루트 | `#customer-chart-root`(모달 밖 별도 루트) | base.html:79 | 고객 차트가 어느 화면에서든 뜨는 선례. |
| ⑨ 플로팅 | 기준판에 **플로팅 버튼 · 고정 창 부품 없음**(기준판 클래스 목록에서 `fab` · `float` · `dock` 0) | — | 새 부품이 된다. |

---

## B. 문진 QR

### B1. 흐름(단계마다 파일:줄)

1. **QR(링크) 발급** — 누가: 웹 예약 상세 [문진 QR] 팝오버 「링크 복사하기」 · 「링크 열기」 · 기기 줄(`B/templates/partials/reservations_display.html:23-33` · 14-19) → `POST /reservations/visits/{visit_id}/display-requests`(`B/routers/reservation_displays.py:96-120` · 쿠키 + CSRF · `reservation.detail` edit `_edit`) / 앱 [문진 QR] → `POST /api/visits/{visit_id}/display-requests`(`B/routers/api/displays.py:87` · 앱 `A/data/reservation_api.dart:40`). 만들기 = `B/services/displays.py:251`(`create`) — 같은 방문 · 같은 종류 열린 요청은 `canceled` 로 닫고 새 `pending`(SPEC-007:656).
   - 토큰 = base64url(HMAC-SHA256(secret, `q|{요청 uuid}|{nonce}`)) **43자**, DB 에는 nonce · sha256 만(`B/policies/displays.py:18-30`). 주소 = `{공개 origin}/q#<토큰>`(`policies/displays.py:45-47`) — 토큰이 `#` 뒤라 서버 접근 로그에 안 감.
   - 수명: 여는 시한 = 만든 뒤 `DAY_DISPLAY_TTL_MINUTES`(기본 **10분**) · 쓰는 시한 = 처음 연 뒤 `DAY_QWEB_FILL_MINUTES`(기본 **60분**) · 제출 1회(`backend/common/config.py:226-227` · `B/services/displays.py:87-91` · SPEC-007:711).
   - 웹 팝오버에는 **QR 그림이 없다**(고침 8 · reservations_display.html:14-19 — 링크 복사 · 새 탭 · 기기로 보내기). QR 그림은 앱 전체 화면(`A/ui/qr_screen.dart:1-6` · SPEC-003 U-27:696)과 태블릿 띄우기(U-29 · U-30).
2. **`/q` 공개 페이지** — `GET /q`(`B/routers/public_pages.py:98-110`) · 로그인 · CSRF 없음 · `Referrer-Policy: no-referrer`. 템플릿 = `B/templates/questionnaire.html:1-13`(빈 껍데기 `[data-day-q]` 하나) — **화면은 day.js 가 그린다**(`B/static/day.js:7552-8235` `startQuestionnaire`(함수 시작 :7564)). 토큰은 읽은 뒤 주소창에서 지우고 탭 `sessionStorage` 에만(day.js:7670-7684).
3. **불러오기** — `GET /api/public/questionnaire`(`B/routers/api/public_questionnaire.py:90-105` · 헤더 `X-Questionnaire-Token`) → `B/services/questionnaire_public.py:212-291`: IP 속도 제한 → 토큰 판정 → KOS 양식(`get-visitor-questionnaire`) · 약관(`get-questionnaire-agreements`) · 고객(내부 `CUSTOMER`) 병렬 → 첫 성공 = 요청 `opened` + `qweb_open` 기록 + 진행 신호. KOS 실패 = 502 `kos_unavailable`.
4. **제출** — `POST /api/public/questionnaire`(public_questionnaire.py:108-137): IP 제한 → 토큰 없음 400 → 본문 검사(`PublicQuestionnaireSubmit`) → 국가번호 검사 → `questionnaire_public.submit`(:307-335) → `_save`(:338-387).
5. **DB 저장** — 요청 `done` 원자적 갱신(`displays.finish`) 뒤 `questionnaire_history` 1행: `source = web_submit` · `language` = 본문 `language` · **`answers` = 본문에서 `language` 만 뺀 전부(JSONB)** · `display_request_id` · `crm_status = sending`(questionnaire_public.py:355-365) + `event_log questionnaire_submit`. 고객에게 200.
6. **KOS 반영** — 응답 뒤 백그라운드 `questionnaire_kos.send_detached`(public_questionnaire.py:136 · `B/services/questionnaire_kos.py:183`) → `adapter.submit_questionnaire`(:111) → KOS 공개 `visitor/open/v1/commands/submit-visitor-questionnaire`(`B/emr/kos/identity.py:38 · 207-212` — 본문 = 저장된 `answers` + `visitorId`). 성공 = `sent` + KOS `questionnaireId` 를 `external_ref` 로 · 실패 = `failed` + `crm_error`. 직원 [다시 보내기] = `POST /reservations/visits/{visit_id}/questionnaire/resend`(SPEC-007:709 · questionnaire_kos.py:195).
7. **KOS 문진 읽기** — 일정 회차 뒤 태스크 `day.emr.sync_questionnaires_hospital`(`B/services/emr_questionnaire_sync.py:1-16 · 165`) — DAY 문진 행이 **하나도 없는** 고객만 KOS 내부 `get-questionnaire-submit/legacy`(identity.py:37 · 214-227) 를 읽어 `source = read` 행으로. 매퍼 = `B/emr/kos/mapper_questionnaire.py:17-41`.
8. **화면 표시** — 예약 상세 「초진 문진」 줄: 작성 필요 / 대기 · 남은 시간 / 입력 중 / 6개월 경과 / 제출됨 · 보냄 · 실패 · [다시 보내기](`reservations_display.html:79-97`) · 값 = `B/services/questionnaire_reads.py:91`(`summary`) · 6개월 = `day_questionnaire_valid_months`(config.py:232 · `policies/questionnaire.py:127-129`). 건강정보 · 뱃지 = `policies/questionnaire.py:150-264`. 고객 차트 「초진 설문 결과」 = `GET /customers/{id}/…/questionnaire`(`B/routers/customer_profiles.py:84-98` → `partials/customer_questionnaire.html:1-23` · 질문 · 답 `dl`). 앱 예약 상세 = 읽기 전용 상태 글자(SPEC-007:709 「앱엔 [다시 보내기]가 없다」).

### B2. 입력 칸 전수표(핵심)

/q 단계 = ① 불러오기 → ② 언어 칩 6 · 「{이름} 님」 · [시작] → ③ 기본 정보 → ④ KOS 양식 쪽마다 → ⑤ 동의 → ⑥ 제출 → ⑦ 끝(day.js:7554). 칸 글자 = `B/presentation/questionnaire_text.py`(cc `text.ts` 6개 언어) — 아래 「화면 문구」는 ko 값.

**정적 칸(③ 기본 정보 · ② 언어)**

| # | 칸(화면 문구 ko · 키) | 입력 형식 | 필수 — 클라이언트 | 필수 — 서버(DAY) | 필수 근거 출처 | KOS 로 보내나 | 저장 칸 |
|---|---|---|---|---|---|---|---|
| 0 | 언어 칩(`langs` 6 · 이름 = `LANG_NAMES`) | 버튼(하나 선택) | 늘 값 있음(기본 = KOS 언어 → 국적 → `en`) | **키 필수**(`language: str` · 기본값 없음 · 빈 글자 허용 · ≤16) | 코드 `schemas/public_questionnaire.py:144` · 근거 문서 없음(DAY 기록만이라고 적힘) | **안 보냄**(저장 때 뺌 — questionnaire_public.py:362) | `questionnaire_history.language` |
| 1 | 이름(`name`) | `input` text · `autocomplete=name` · KOS 미리 채움 | ✓ — `trim() !== ""`(day.js:7832) · 「 *」 | ✓ — `min_length=1` · ≤100(:145) · 공백만이면 통과(trim 안 함) | **KOS 필수**(`SubmitVisitorQuestionnaireCommand.required` 에 `name` — openapi.yaml:15164-15168) | ✓ | `questionnaire_history.answers.name` |
| 2 | 생년월일(`dob`) | `input type=date` · `autocomplete=bday` · 미리 채움(yyyyMMdd → yyyy-mm-dd) | ✓ — `^\d{4}-\d{2}-\d{2}$`(day.js:7833) · 「 *」 | ✓ — `pattern ^\d{8}$`(:146-148) | **KOS 필수**(`dateOfBirth` · 「8자리 `yyyyMMdd`」 — openapi.yaml:15164-15168 · 15193-15198) | ✓ `dateOfBirth` | `answers.dateOfBirth` |
| 3 | 성별(`gender` · 여성 / 남성) | 라디오 2(`FEMALE` · `MALE`) · 미리 채움(둘 밖 값이면 선택 안 됨) | ✓ — `gender !== null`(day.js:7834) · 「 *」 | △ — **키 필수**(`gender: str` · 기본값 없음)이나 **빈 글자 허용**(min_length 없음 · ≤16 · 값 목록 검사 없음 — :149) | **KOS 필수**(`gender` · enum `GENDER_UNSPECIFIED` · `MALE` · `FEMALE` — openapi.yaml:15199-15210). 화면엔 `GENDER_UNSPECIFIED` 선택지 없음 | ✓ | `answers.gender` |
| 4 | 국가 번호(`countryCode`) | `select`(빈 칸 + 서버 `dialOptions` = 예약 등록 창 목록 · 글자 예 「+82 대한민국」) · 미리 채움(목록 밖 = 빈 값) | 조건부 — **휴대폰이 있으면** 필수(day.js:7835 · 「꺼진 이유 글자 없음」) · 칸에 「 *」 표시 없음(`field(…, false, …)` — day.js:8094) | 조건부 — 번호가 있는데 비면 400 `invalid_request` `field=phone.countryCode`(:167-170 · public_questionnaire.py:130-132) · 숫자만으로 바꿈(:123-126) | **KOS 실측**: 빈 국가번호 = KOS 공개 제출 500 `RuntimeException`(SPEC-007 고침 10 ④ :851 · OQ-D51 닫음 :1555 · be-probe 4-R1c). KOS 문서: `phone` 을 보내면 `countryCode` · `phoneNumber` 둘 다 required(`protos.Phone` — openapi.yaml:9943-9947) · 파싱 불가 = 400 `countryCode NotAvailable`(:4238-4246) | ✓ `phone.countryCode`(DAY 는 `phone` 객체를 늘 보냄 — day.js:7979-7982) | `answers.phone.countryCode` |
| 5 | 휴대폰(`phone`) | `input type=tel` · `inputmode=numeric` · 국가번호별 `-` 묶음 표시 · 숫자만 저장 | ✗ | ✗(기본 `""` · ≤32 · 숫자만 — :121) | 근거 없음(필수 아님의 근거도 문서에 없음). KOS 문서: 「전달하면 내원객 정보의 휴대폰 번호도 갱신」(openapi.yaml:15211-15216) · 빈 번호 + 빈 국가번호를 KOS 가 받는지 **확인 안 됨** | ✓ `phone.phoneNumber` | `answers.phone.phoneNumber` |
| 6 | 주소(`address`) | `input` text · `autocomplete=address-line1` | ✗ | ✗(기본 `""` · ≤300) | 근거 없음. KOS: 선택(「기존 내원객 주소 정보가 있을 때만 내원객 정보에도 반영」 — openapi.yaml:15172-15177) | ✓ | `answers.address` |
| 7 | 상세 주소(`addressDetail`) | `input` text · `autocomplete=address-line2` | ✗ | ✗(기본 `""` · ≤300) | 근거 없음. KOS: 선택(:15178-15183) | ✓ | `answers.addressDetail` |
| — | (금지) 주민등록번호 `registrationNumber` · 발음명 `phoneticName` | 칸 없음 | — | 보내면 **400**(스키마 forbid + `policies/questionnaire.py:63-64` `FORBIDDEN_FIELDS`) | cc `FORBIDDEN_FIELDS` 그대로(SPEC-007:707). KOS 에는 칸이 있음(선택 · openapi.yaml:15217-15228) | 안 보냄 | — |

**동적 칸(④ KOS 양식 · ⑤ 동의) — 칸 수는 지점 KOS 양식이 정한다(고정 수 없음)**

| # | 칸 | 입력 형식 | 필수 — 클라이언트 | 필수 — 서버(DAY) | 필수 근거 출처 | KOS 로 보내나 | 저장 칸 |
|---|---|---|---|---|---|---|---|
| 8 | 양식 질문(KOS `pages[].questions[]` · 제목 = KOS 글자 · 번역 = `translsMap`) | 선택지 전부 `*SELECT_BOX` = 라디오 · 그 밖 = 체크박스 · 선택지 하나가 `INPUT_BOX` = 글 칸(day.js:7726-7755) | 질문 객체에 `required` · `isRequired` · `essential` 중 하나가 `true` 일 때만 「 *」 + [다음] 막음(day.js:7748-7751 · 7822-7830) | **검사 없음** — 서버는 질문별 필수를 보지 않는다(`answers[]` 는 ≤500 · 항목마다 `parentQuestionId` · `parentQuestionTitle` · `id` · `title` 키만 확인 — :160-179) | **근거 없음** — KOS 공개 문서의 질문 스키마(`protos.visitor.Questions` = `questionId` · `title` · `sequence` · `answers` · `translsMap` — openapi.yaml:24899-24928)에 필수 표시 칸이 없다. DAY 시험 픽스처에도 질문 `required` 없음. 실제 KOS 응답에 이 칸이 오는지 **확인 안 됨**(→ 오지 않으면 화면의 질문 필수는 늘 꺼진 상태) | ✓ 고른 선택지마다 한 줄(`answers[]` — 선택지 원본 + `parentQuestionId` · `parentQuestionTitle` · `inputText` · `subText` — day.js:7840-7860) | `answers.answers[]` |
| 9 | 선택지 보충 글(`isSubText` 선택지 · 메신저 질문의 「없음」 밖 선택지) | 고르면 아래 `input`(자리 글자 = KOS `subText` 또는 「내용을 적어 주세요」) | ✗ | ✗ | 근거 없음. 메신저 질문 판정 = 저장된 한국어 원문 제목 전체 비교 「사용 중인 메신저 (복수 선택 가능)」(day.js:7818-7822 · SPEC-007 고침 10 ⑤ :853) | ✓ `subText` | 같은 `answers[]` 줄 |
| 10 | 「없음」 배타 | 복수 질문에서 「없음」 과 다른 답이 같이 켜지지 않음 | (동작) | ✗ | SPEC-007 고침 10 ⑤ ④(day.js:7797-7815) | — | — |
| 11 | 약관 동의(KOS `agreements[]` · 글자 = KOS · 번역 키 = `agreementKey`) | 체크박스 · 2개 이상이면 「모두 동의」 | 약관 객체 `required === true` 인 것은 체크해야 [제출] 켜짐 · 「(필수)」 표시(day.js:7836-7839 · 8202-8203) | **검사 없음** — 항목마다 `agreed` 가 bool 인지만(:180-182) · 필수 약관을 안 해도 400 아님 | **KOS 약관의 `required` 칸**(`protos.visitor.QuestionnaireAgreement` · `SubmittedQuestionnaireAgreement` 둘 다 `required` 칸 있음 — openapi.yaml:24830 · 25011). KOS 가 필수 미동의를 거절하는지 **확인 안 됨** | ✓ 받은 약관 객체 그대로 + `agreed` | `answers.agreements[]` |

**대조(검증 §8)**:

- 템플릿 `questionnaire.html` 의 `input` / `select` / `textarea` = **0**(껍데기만 · 기준판 `questionnaire.html` · `questionnaire-no-token.html` 도 0 — `grep -c`). 칸은 전부 day.js 가 만든다.
- day.js 정적 칸 = **7 칸**(이름 · 생년월일 · 성별(라디오 2) · 국가번호 select · 휴대폰 · 주소 · 상세 주소 = 컨트롤 8개) + 언어 칩 버튼 6.
- 제출 스키마(`PublicQuestionnaireSubmit`) 칸 = **10**(`language` · `name` · `dateOfBirth` · `gender` · `phone.countryCode` · `phone.phoneNumber` · `address` · `addressDetail` · `agreements[]` · `answers[]`).
- 대응: 정적 7 칸 ↔ 스키마 7(`name`~`addressDetail`) **일치** · 스키마 나머지 3 = `language`(칩 · 입력 칸 아님) · `agreements[]`(⑤ 동적) · `answers[]`(④ 동적). 차이 0.
- 응답 `prefill` 칸 6(`name` · `phone{2}` · `address` · `addressDetail` · `dateOfBirth` · `gender` — :45-55) = 정적 7 칸과 같은 칸(국가번호 · 휴대폰이 `phone` 하나로 묶임).

### B3. KOS 가 실제로 요구하는 것

- **쓰기(KOS 공개 `submit-visitor-questionnaire`)** — openapi.yaml:4203-4246 · 15162-15240:
  - 최상위 required = **`visitorId` · `name` · `dateOfBirth` · `gender`** 4개. 나머지(`phone` · `address` · `addressDetail` · `agreements` · `answers` · `phoneticName` · `registrationNumber`)는 선택.
  - `phone` 을 보내면 `countryCode` · `phoneNumber` 둘 다 required(`protos.Phone` :9943). 빈 국가번호 + 번호 = KOS 500 실측(SPEC-007:851).
  - 답 한 줄(`protos.visitor.SelectedAnswer` :24929) required = `id` · `title` · `subText` · `inputText` · `parentQuestionId` · `parentQuestionTitle` · `inputType`(7개). DAY 서버는 그중 4개만 검사(:16 `ANSWER_KEYS`), 화면은 7개 모두 실어 보냄(day.js:7848-7857).
  - 약관 한 줄(`SubmittedQuestionnaireAgreement` :25011) required = `id` · `title` · `required` · `agreed`.
  - 부작용: KOS 고객 성별 · 생년월일 · 주소 · 휴대폰 · 동의를 바꾼다(openapi.yaml:4209 · SPEC-007:708 「받아들인다」).
- **읽기(양식)** — 공개 `get-visitor-questionnaire`(identity.py:34 · 176-187): 질문 스키마에 필수 표시 칸 **없음**(B2 #8). 선택지 `inputType` enum = `CHECK_BOX` · `SELECT_BOX` · `INPUT_BOX` · `DISCOUNT_SELECT_BOX`(openapi.yaml:24609-24658).
- **읽기(제출 기록)** — 내부 `visitor/questionnaire/v1/queries/get-questionnaire-submit/legacy`(identity.py:37 · 214-227) — 그 고객 **첫** 제출 한 건 · 400 = 없음.
- **HAR**(`reference/2026-12-02-kos-har/INDEX.md`): 「KOS 경로 → HAR」에 공개(`visitor/open/…`) 문진 세 경로는 **없음**(HAR 는 KOS 웹 내부 API 기록). 내부 읽기 `get-questionnaire-submit/legacy` = 24개 HAR(INDEX.md:276). KOS 자체 문진 링크 발급 `visitor/questionnaire/v1/commands/issue-questionnaire-link` = `설문전송.har`(INDEX.md:30 · 275) — DAY 는 이 경로를 쓰지 않는다(DAY 는 자체 토큰).
- **공개 API 정책**: SPEC-002 :1133-1139 — 사용자 2026-11-27 「우리 다 내부 api 만 쓸 거야」로 공개 호출을 새로 두지 않고 남은 것은 목록만 — 그 목록에 문진 세 경로(양식 · 약관 · 제출)가 남아 있다(줄 번호는 지금 `identity.py:34-38` · 스펙 표기 :29-31 과 다름).

### B4. 디자인 현황

- **기준판 화면**: `pages/_no-rail/public/questionnaire.html`(첫 화면 · 繁體中文 선택 상태) · `questionnaire-no-token.html`(토큰 없음) — **2장뿐**. ③ 기본 정보 · ④ 양식 쪽 · ⑤ 동의 · ⑦ 끝 · 오류 화면은 떠 있지 않다(정적 파일에선 fetch 가 안 됨 · README :12). 스크린샷 `_check/questionnaire.png`(가로 1440 데스크톱 폭 · 가운데 560 칸 · 칩 줄 끝 「Bahasa Indonesia」 글자가 잘려 보임).
- **문진 화면 클래스**(`B/static/day.css:8042-8225` · 원본 `B/styles/app.css:8171~`): `day-q` · `__shell`(max-width **560px** · 가운데) · `__center` · `__spin` · `__chips`(가로 스크롤 `overflow-x:auto`) · `__chip` · `__hello`(26px) · `__intro` · `__wide`(max 320) · `__fail` · `__head` · `__head-row` · `__title` · `__count` · `__bar` · `__bar-fill` · `__body` · `__foot` · `__prev` · `__next` · `__field` · `__label` · `__req` · `__input` · `__row` · `__question` · `__qtitle` · `__choice`(`.is-on`) · `__mark` · `__err` · `__done`. medikit 부품 = `ms-btn ms-btn--primary|--outline ms-btn--l` · `ms-input`. `day-q` 전용 `@media` **없음**(폭 대응 = max-width 560 + 100% 하나). viewport meta = base.html:7.
- **페이지 무게**: `/q` 는 `base.html` 을 상속 → 직원 화면과 같은 `medikit.css` · `day.css` · `htmx` · `htmx-ext-sse` · `day.js`(2cc43a30 기준 12,659줄)를 모두 싣는다(base.html:14-19). 로그인 세션이 없으니 알림 스트림(`data-day-notify`)은 안 붙음.
- **QR 화면 클래스**: 웹 [문진 QR] 팝오버 = `day-pop day-menu day-res-dp__pop` · `day-res-dp__f` · `day-menu__row` · `day-res-dp__slot` · `day-res-dp__targets` · `day-res-dp__empty`(기준판 `res-detail-qr.html` · `reservations_display.html:8-33`). 진행 글자 = `day-res-dp__badge is-pending` · `day-res-dp__kos(.is-failed)` · `day-res-dt__sub` · `day-res-dp__to`. QR 그림 없음. 앱 QR = 흰 바탕 · [닫기] · 한국어 + 영어 안내 · 짧은 변 60% QR · 남은 시간 · 화면 꺼짐 막기(`A/ui/qr_screen.dart:1-6`).
- **다국어**: 화면 글자 6개 언어(ko · ja · zh-Hans · zh-Hant · en · id — `policies/questionnaire.py:19` · `presentation/questionnaire_text.py`) · 처음 언어 = KOS 고객 `language` → 국적표 → `en`(policies:106-113) · 양식 · 선택지 · 약관 글자 = KOS `translsMap`(번역 없으면 원문 · day.js:7593-7596). 국가번호 목록 글자 = 예약 등록 창 목록 그대로(한국어 국가 이름 예 「+82 대한민국」 — schemas/public_questionnaire.py:42 · policies:183-186) — 언어 칩과 무관. 생년월일 = 브라우저 기본 날짜 고르기(`type=date`). 「없음」 · 메신저 질문 판정은 **한국어 원문 제목** 비교(day.js:7797 · 7818).
- **여권**: /q 에는 여권 칸이 없다 — 외국인 신분확인은 별도 [여권 스캔] 흐름(태블릿 · 앱 · SPEC-003 U-28 · SPEC-007 §3 「태블릿 띄우기」).
- **기준판 이후 바뀐 것**(`git log d3a54894..2cc43a30`): `/q` 화면 CSS 블록 · day.js `startQuestionnaire` 함수 = **바뀌지 않음**(두 sha 에서 해당 구간 md5 같음). `questionnaire.html` · `public_pages.py` · 공개 API · 스키마 · `questionnaire_text.py` · `questionnaire_public.py` = 변경 0. 바뀐 것 3 파일: `partials/reservations_display.html`(`3be71269` #345 · `c7fbba19` #346 — 예약 상세 [문진 QR] 자리 = 「초진 문진」 줄 오른쪽 · 고침 19 D4) · `partials/customer_questionnaire.html`(새 파일 · `332b1ca9` 「show initial questionnaire results」 · `4bec9a2e`) · `policies/questionnaire.py`(+14 · 같은 커밋들).

### B5. 스펙 흩어짐

**문진 전용 SPEC: 없음**(`products/day/20-spec/` 13개 중 문진 · QR 이름 파일 없음 · `git ls-tree … | grep -i question` 0).

| 스펙 · 절 | 한 줄 요약 |
|---|---|
| SPEC-007 §3 「태블릿 띄우기 · 문진 QR · 여권 스캔」(:641) | 띄우기 요청 만들기 · 수명 · 기기 하나 · 진행 신호 · 규칙 1 ~ 9(F6 공개 origin) |
| SPEC-007 §3 「고객 문진 웹 — 공개 페이지 · 공개 API」(:695-717) | `/q` · 공개 API 2 · 단계 · 글자 · 언어 · 불러오기 · 제출 순서(DAY 먼저) · KOS 부작용 · 다시 보내기 · 고착 · 링크 수명 · 보안 · 오류 코드 |
| SPEC-007 §3 「KOS 문진 읽기」(:718) | 일정 회차 뒤 별도 태스크 · 내부 legacy 경로 |
| SPEC-007 고침 10 ④(:846-851) | 국가번호 고르기 · 자동 `-` · 숫자만 · 번호 있으면 국가번호 필수(OQ-D51 · D58 닫음) |
| SPEC-007 고침 10 ⑤(:853) | 메신저 아이디 · 쪽 제목 `>>` 앞만 · 튐 없앰 · 「없음」 배타 |
| SPEC-007 고침 10 ⑲(:939) | 문진 정본 = DAY(KOS 읽기는 DAY 기록 없는 고객만) |
| SPEC-007 D4(:1019) · D6(:1052) · E4(:1118) | [문진 QR] 자리 · 제출 글자 날짜 + 시각 · 입력 중 줄 값 |
| SPEC-007 §5 OQ-D37(:1542) | 고객 문진 웹 화면 모양 = 「DAY 웹 토큰 · 모바일 한 칸 · cc 단계 순서 · **시안 없음**」 |
| SPEC-007 케이스(:1261) · OQ-D51 · D58(:1555 · 1559) | 국가번호 빈 값 케이스 · 닫힌 OQ |
| SPEC-003 U-27(:696) · U-29 · U-30 | 앱 문진 QR 전체 화면 · 태블릿에 보내기 · 띄우기 받기 |
| SPEC-006 개정 ⑭(:91 · :765) | 예약 스트림 `display` 신호(문진 저장 · KOS 보냄 상태) |
| SPEC-005 2026-11-25 개정(:47-49 · :371) | 띄우기 푸시(「고객 입력 요청」) · 기기 하나 실시간 |
| SPEC-000 `display_request`(:1673) · `questionnaire_history`(:1789) | 테이블 칸 · 규칙(부분 유일 · `crm_status`) |
| SPEC-002 :1133-1139 | 남은 KOS 공개 호출 목록 — 문진 세 경로 |
| SPEC-012 :80 · :154 | 일정 회차가 문진 태스크 발행(소켓 뒤에도 그대로) |
| SPEC-008 :314 | `/agency` 가 `/q` 를 선례로 씀(같은 도메인 화면 한 장 + JS) |

---

## C. 정할 것(질문만 — 추천 · 결론 없음)

채팅

1. 웹 채팅의 **자리**: A5 ① ~ ⑨ 중 어디인가(레일 새 메뉴 · 헤더 탭 · 오른쪽 패널 탭 · 팝오버 · 모달 · 플로팅 등). 판 화면(예약 · 시술 현황) 위에서도 열려야 하는가, 채팅 화면으로 옮겨 가야 하는가?
2. 웹 채팅 **범위**: A1 23줄 중 웹에 넣을 것은 어디까지인가(특히 사진 · 동영상 보내기, 전달, 방 정보 · 모아보기, 그룹 이름 바꾸기, 메시지별 읽음 수)?
3. 웹에서 **동영상 보내기**를 넣는다면 썸네일 · 길이 · 크기를 브라우저가 만들어 보내는 계약을 그대로 둘 것인가? JPEG 이 아닌 사진(PNG · HEIC)을 웹에서 어떻게 할 것인가?
4. 앞단 Caddy **본문 6MiB 상한**이 `/api/chat/videos`(계약 90MB)에도 걸려 있다(A2) — 앱 · 웹 공통의 기존 문제인지 운영에서 확인하고 처리할 것인가(SPEC-004 OQ-C4)?
5. **SSE 연결 수**: 웹 탭마다 채팅 스트림이 하나 더 붙으면 SPEC-006 OQ-R39(= SPEC-007 OQ-D26 · B42)가 다시 걸린다 — 이 OQ 를 먼저 닫을 것인가(운영 HTTP/2 확인 / 한 스트림으로 합침)?
6. **웹 알림**: SPEC-005 :99 · :184 의 「채팅은 웹 OS 알림에 넣지 않는다 · 다음 스펙」을 이번에 바꿀 것인가? 바꾼다면 OS 알림 · 탭 제목 · 레일 배지 · 화면 안 배너 중 무엇인가? 설정 「채팅」 스위치(지금 앱 푸시 · 배너만)가 웹에도 걸리는가?
7. **권한**: 웹 채팅 화면에 직무 권한 키를 걸 것인가, 앱처럼 「활성 직원이면 누구나」인가(SPEC-004 :318 「새 권한 키를 만들지 않는다」)?
8. **스펙 문장**: SPEC-004 §3(:330 「Bearer · CSRF 없음」 · :431 · :440 · :537)을 웹 쿠키 + CSRF 까지 넓힐 것인가, 웹 채팅을 새 SPEC 으로 둘 것인가? 코드 docstring(chat.py:3-4 「웹 쿠키는 CSRF」)과의 차이도 같이 정하는가?
9. 같은 사람이 앱과 웹을 **동시에** 열었을 때 읽음 · 배너 · 푸시를 어떻게 다룰 것인가(지금 푸시는 기기에만 · 앱 배너는 앱만)?
10. 웹 디자인 기준: 앱 채팅 「디자인 최대한 유지」(SPEC-004 :20 원천 문장 — 프로토 앱 기준)를 웹에도 적용하는가, 기준판 웹 부품(예: 예약 요청 스레드 `day-rq-cmt`)으로 그리는가?

문진 QR

11. 사용자가 「마음에 안 든다」고 한 **필수값**은 B2 의 어느 줄인가 — 이름 · 생년월일 · 성별(KOS 필수 근거 있음), 국가번호 조건부(KOS 500 근거), 약관 필수(KOS `required` 칸), 양식 질문 필수(근거 없음 · 실제로 켜지는지 확인 안 됨)?
12. KOS 가 필수로 요구하는 `name` · `dateOfBirth` · `gender` 를 화면에서 빼거나 선택으로 바꾸려면, KOS 제출을 어떻게 할 것인가(미리 채움 값 그대로 보내기 · `GENDER_UNSPECIFIED` 보내기 · KOS 제출 안 함 등 중 무엇인가)?
13. 양식 질문 필수를 **KOS 응답 칸**(문서에 없음)으로 볼 것인가, DAY 가 정하는 규칙으로 둘 것인가? 실제 지점 양식 응답에 `required` 류 칸이 오는지 데모 지점에서 확인할 것인가?
14. 필수 약관 미동의 · 필수 질문 미응답을 **서버도 막을 것인가**(지금은 화면만)?
15. 휴대폰 · 주소 · 상세 주소를 계속 받을 것인가(KOS 선택 · 받으면 KOS 고객 값을 덮음 — openapi.yaml:4209)?
16. 디자인을 새로 그린다면 기준은 무엇인가 — 지금은 「시안 없음」(SPEC-007 OQ-D37) · 기준판도 첫 화면 · 토큰 없음 2장뿐이다. 기본 정보 · 양식 쪽 · 동의 · 끝 · 오류 화면을 먼저 기준판에 떠 둘 것인가?
17. `/q` 가 직원 화면과 같은 `base.html` · `day.js` 전체를 싣는 지금 구조를 유지하는가?
18. 국가번호 목록 글자(한국어 국가 이름)와 「없음」 · 메신저 질문 판정(한국어 원문 비교)을 외국인 화면에서 그대로 둘 것인가?
19. KOS 공개 경로 정책(SPEC-002 :1133 「새 공개 호출 안 둠 · 남은 것 목록만」) 아래에서, 문진 개편이 공개 문진 경로 세 개를 계속 쓰는가?
20. 웹 예약 상세 [문진 QR] 팝오버에는 QR 그림이 없다(고침 8) — 개편 범위에 웹 QR 그림 표시가 들어가는가, 고객 폰 · 태블릿 · 앱 QR 경로만 다루는가?
