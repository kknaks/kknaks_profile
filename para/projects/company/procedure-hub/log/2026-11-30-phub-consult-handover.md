# 작업 요약 — phub-consult-handover (procedure-hub)

기간: `2026-11-30` ~ `2026-11-30`
결과: 인수인계서 작성 · 프로필 main 머지 · 앱 넘김 문서에서 링크(clinic_chat PR #5)

## 1. 무엇을 했나

명동점 상담봇을 개발자에게 넘긴다(사용자 11-30). 개발자는 이 일을 모르므로 「어디에 무엇이 있고 · 명동점 무엇을 썼고 · 어떻게 매핑했고 · 어떻게 띄우고 부르나」를 한 문서로 묶었다.
writer 워커가 앞 두 작업(phub-consult-demo · phub-consult-upgrade) 아카이브와 clinic_chat main `2b6d8c9` 코드를 근거로 `para/projects/company/procedure-hub/consult-bot-guide.md` 를 썼고(11-30 사용자 지시로 `reference/2026-11-30-consult-bot/` 로 옮김), 실물 서버(포트 18271)를 띄워 HTTP 경로 14개를 한 번씩 불러 응답 꼴을 넣었다.
한계 · 측정은 앱 레포 `docs/consult-handover.md` 를 되풀이하지 않고 링크했다.

## 2. 적용한 기술·개념

- **인수인계 문서 = 근거 링크 + 실물 호출 예** — 레퍼런스를 코드 읽기만으로 쓰지 않고 서버를 띄워 실제 응답(SSE 조각 · 장부 칸)을 뽑아 넣었다
  - 왜 이걸 골랐나: 코드에서 추린 응답 꼴은 실제와 어긋나기 쉽다(실물 e2e 없이 done 금지 규칙)
  - 무엇이 어려웠나: 공개 레포라 가격 · 키 · 실명을 지운 채 예를 남겨야 했다 — 가격 숫자만 `<지움>` 으로 바꾸고 나머지는 실물 그대로, grep 으로 0 확인
  - 근거: `orchestration/work/_archive/procedure-hub/phub-consult-handover/handover-report.md` §1 근거 목록
- **모르는 것은 「확인 안 됨」** — 매핑 재생성 스크립트 위치 · 병원 답변 여부 · 매핑 JSON 전달 경로를 추측으로 메우지 않고 문서에 열린 것으로 남겼다
  - 근거: `handover-report.md` §3

## 3. 막혔던 것 / 사고

- 마감 스크립트 dry-run 이 2분 넘게 멈춤 → 자식 프로세스를 보니 `docker ps` 가 응답 없음(로컬 docker 데몬 멈춤) → 이 워크트리는 docker 스택이 마운트한 적이 없어 docker 검사만 막고 돌렸다. 데몬 자체는 못 풀었다(사용자 몫).

## 4. 결정

| 날짜 | 결정 | 왜 |
|---|---|---|
| 2026-11-30 | ~~인수인계서 위치 = `para/projects/company/procedure-hub/consult-bot-guide.md`(gold-api-guide 옆)~~ → 11-30 `reference/2026-11-30-consult-bot/consult-bot-guide.md` | 사용자 처음 지시가 「레퍼런스에」 — 코디가 위치를 되물어 잘못 놓음 |
| 2026-11-30 | 한계 · 측정은 앱 넘김 문서 링크로만 | 같은 사실을 두 곳에 두지 않는다 |

## 5. 날짜별 로그

- `2026-11-30` writer 발주 → 인수인계서 377줄 · 실물 호출 14 경로 · 코디 검토 → 마감

## 6. 산출물

- 문서: `reference/2026-11-30-consult-bot/consult-bot-guide.md`
- 앱 링크 PR: kknaks/clinic_chat #5
- 리포트: `handover-report.md`

## 7. 잔여

- 매핑 JSON 재생성 스크립트 위치 확인 안 됨 — 지금은 JSON 파일이 정본
- 병원에 물은 시술 6 · 제품 8 답변 여부 확인 안 됨
- 매핑 JSON(git 제외)은 개발자에게 파일로 따로 전달해야 함
- 로컬 docker 데몬 응답 없음(마감 중 발견)

<!-- work-links:start -->
## 작업 기록

- [[orchestration/work/_archive/procedure-hub/phub-consult-handover/README|phub-consult-handover]]
<!-- work-links:end -->
