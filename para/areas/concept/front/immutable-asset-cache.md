---
type: concept
id: immutable-asset-cache
title: 내용 해시 주소 + immutable 캐시 — 정적 파일을 한 번만 보낸다
aliases:
  - 정적 파일 캐시
  - immutable
  - 캐시 버스팅
  - cache busting
  - 내용 해시 주소
  - 장기 캐시
  - 정적 파일 압축
up:
  - 2026-12-11-day-front-refactor
tags:
  - web
  - 캐시
  - 성능
---

# 내용 해시 주소 + immutable 캐시 — 정적 파일을 한 번만 보낸다

정적 파일 주소에 **내용의 해시**를 붙이고(`day.js?v=<해시>`), 그 주소의 응답을 `Cache-Control: public, max-age=31536000, immutable` 로 내린다. 내용이 바뀌면 주소가 바뀌므로 캐시를 무효화할 일이 없고, 안 바뀌면 브라우저는 서버에 묻지도 않는다.

## 정의

- **해시가 붙은 주소** → `immutable` · 1년. 재배포해도 안 바뀐 파일은 다시 안 받는다
- **해시가 없는 주소**(또는 자리표시 값) → `no-cache`. 매번 ETag 로 물어 304 를 받는다
- **ETag = 내용 해시** — 수정 시각이 아니라 내용으로. 배포마다 파일 시각이 바뀌어도 304 가 난다
- **압축은 한 번** — 요청마다 누르지 않고 처음 한 번 눌러 메모리에 둔다. `Vary: Accept-Encoding`
- 오류 응답(404)에는 캐시 머리를 안 붙인다

## 왜 중요한가

- 압축 없는 JS + CSS 860KB 를 배포 때마다 다시 받던 것이, 처음 한 번 210KB 로 줄고 그 뒤로는 0 이 됐다
- 코드를 줄이는 것(나누기 · 페이지별 번들)보다 **싸고 먼저** 할 수 있다 — 구조를 안 건드린다

## 경계와 오해

- **해시 없는 주소에 `immutable` 을 주면 낡은 파일이 1년 남는다** — 되돌릴 방법이 없다(사용자 브라우저 안에 있다). 조건을 주소의 해시 유무로 건다
- 어디서 할지는 구조가 정한다 — 앞단 프록시가 여러 환경 공용이고 메모리가 빠듯하면 앱에서 한다
- 프록시가 `Accept-Encoding` 없는 요청을 받아 원본에 압축으로 요청하고 풀어 주기도 한다 — 본문은 정상이고 ETag 글자만 달라진다
- 글꼴은 이미 압축된 형식(`woff2`)이라 다시 누르지 않는다. 대신 MIME 을 맞춘다(`font/woff2`)
- 캐시가 듣는지는 **배포된 주소에서** 응답 머리로 확인한다 — 로컬과 앞단이 다르다

## 함께 보는 개념

- [[caching]] — 캐시 일반
- [[stale-while-revalidate]] — 낡은 것을 먼저 주고 뒤에서 새로 받는 다른 전략
- [[reverse-proxy]] — 앞단에서 할 때
- [[dev-prod-parity]] — 운영과 같은 조건으로 확인

## 출처

- [[2026-12-11-day-front-refactor]] §2 — DAY `backend/day/web.py` `StaticAssets(StaticFiles)`. dev 실측: `day.js?v` gzip 147,333B · immutable · vary · 304 · `v` 없으면 no-cache · 전송량 860,744B → 209,854B · 압축본 메모리 213KB. Caddy 는 dev · prod 공용 · 128m 라 안 건드림(`be-stage1-report.md` · `review-stage1-report.md` · CENTURION_DAY#368)
