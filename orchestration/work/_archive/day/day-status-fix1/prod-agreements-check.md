# prod 명동점 KOS 공개 문진 약관 — 읽기 1회 (2026-12-09)

- 호출: `POST https://open-api.kos-solution.com/visitor/open/v1/queries/get-questionnaire-agreements` 본문 `{}` → **200** (1회)
  - 앞단 `open/authorization/commands/exchange-token`(공개 키 → 토큰 · 200) 1회 — `client.open` 과 같은 순서. 헤더는 `Authorization: <토큰>` 만(공개 경로는 UA 안 실음 · `client.py:595-597`)
- 키: `~/.config/day/prod-values.local.json` `kos_operating.open_api_key_source` 가 가리키는 `ax-clinic-project/scripts/.env` `KOS_API_tenent`(값 출력 · 복사 안 함). 시스템 로그인 · VM · Key Vault 안 씀 · 쓰기 0
- 응답 꼴: `{"data": [ ... ]}` — 약관 **2개**

| # | title | type | required | 본문 |
|---|---|---|---|---|
| 1 | 개인정보 수집 이용 동의 | `PERSONAL_INFORMATION` | **true** | 본문 글 없음 · `link` = 병원 사이트 privacy-policy 페이지 |
| 2 | 마케팅 정보 수신 동의 | `ADVERTISEMENT` | false | 본문 글 없음 · `link` = 병원 사이트 reservation 페이지 |

- 칸: `id` · `title` · `link` · `required` · `type` · `translsMap.title.translation`(1번 ja/en/zh · 2번 ja/en/zh/th/ru/id)
- `agreementInformationalNotification`(정보성 알림)에 해당하는 type 은 **없다** — 2개뿐.
