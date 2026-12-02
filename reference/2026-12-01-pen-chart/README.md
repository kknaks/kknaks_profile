# 2026-12-01 펜차트(KOS 동의서 템플릿) 원본

KOS 「펜차트」 = `image/agreement-template` (템플릿 목록 · 분류 목록 · 이미지 서명 URL).

| 폴더 | 지점 | tenant | 분류 | 템플릿 | 쓰임 |
|---|---|---|---|---|---|
| `demo/` | 데모(세라미크 명동 DEMO) | `6a793cd92416d118817a09b1` | 5 | 7 | dev 마이그레이션 |
| `myeongdong/` | 명동점(운영) | `6a85064f2416d11881e84659` | 5 | 64 | prod 마이그레이션 |

- 각 폴더: `catalog.json`(`categories[]` · `templates[]` KOS 응답 그대로) + `images/<fileName>`
- 템플릿 필드: `id · title · fileName · categoryId · categoryTitle · order · createdDateTimeUtc · updatedDateTimeUtc`
- 분류 필드: `id · title · order · createdDateTimeUtc · updatedDateTimeUtc`
- 데모는 KOS 에 있는 그대로다 — 분류 이름과 문서 언어가 어긋난 줄(「중국어」 분류에 `_일본어` 문서)이 있고 order 2 가 둘이다. 고치지 않았다.
- `펜차트 다운로드 .har` = 명동점 KOS 웹 캡처(사용자). 서명 URL 이 들어 있다.
- 받은 방법: `fetch_pen.py <out> <tenant>` — `~/.config/day/kos-test-account.env`(imkrmin) 로 sign-in → 읽기만 → UA `(local-ref)` 로그인 해제.
