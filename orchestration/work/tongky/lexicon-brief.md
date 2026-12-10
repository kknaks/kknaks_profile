# 발주서 — 2차 튜닝 공통 단어집 `eval/tuning/lexicon.json`

## 목적
통키 평가 2차(튜닝)에서 Soniox · DeepL 에 넣을 **공통 단어집** 하나를 만든다. 테스트할 때 실행기가 이 파일에서 엔진 형식(Soniox terms · translation_terms / DeepL spoken_terms · glossary)으로 뽑는다. 이번 작업은 **원천 파일 하나만** 만든다(엔진 형식 변환 · 실행기 수정은 하지 않는다).

## 넣을 말 (세 종류)
| 종류 | 원천 | 비고 |
|---|---|---|
| 시술명 | ① `para/projects/summer-star/interpret-pwa/eval/check/names-by-lang.json` (240 이름 · 언어별 정답/허용 표기) ② 운영 통키 사전 시드 .11 — 레포 `/Users/kknaks/git/toy_pr2/interpret-pwa` 의 `git show 56e43a0:back/seed/glossary.json` (170 term · proper 74) | 둘을 ko 대표명으로 합친다. 겹치면 한 줄. 표기가 다르면 둘 다(대표 1 + aliases) |
| 부위 | 상담 부위 표준 49개 — `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-03-counseling-data/단계/표준부위.csv` 의 **부위 이름 칸만** | 이 폴더는 건강 정보가 든 비공개 자료다. **부위 이름 49개 외에는 아무것도 옮기지 않는다**(메모 원문 · 방문 수 · 포함/제외 설명 금지) |
| 증상 · 고민 | Procedure Hub 의 고민(concern) 목록 — `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/` 아래 procedure-hub 자료(`2026-11-03-procedure-hub-data-and-traversal` 등)에서 고민 이름 목록을 찾는다 | 공개 데이터. 못 찾으면 멈추고 ask 로 묻는다(상담 메모 원문에서 뽑지 말 것) |

## 하면 안 되는 것 — 시험 누수
- **시험 문장(`eval/data/*`) · 1차 결과(`eval/results/*`) · 판정 사유를 보고 낱말을 고르거나 더하지 않는다.** 시험에서 틀린 말만 넣으면 점수가 부풀려진다. 원천 목록에 있는 것만 넣는다.
- 문장 · 문맥 · 예문을 넣지 않는다. 낱말과 언어별 표기만.

## 언어별 표기
- 언어 7개: ko · zh(간체) · zh-Hant(대만 번체) · yue(광둥어, 홍콩 번체) · ja · en · th.
- 시술명: 원천에 있는 표기를 그대로 쓴다(names-by-lang 의 정답 표기 = 대표, 허용 표기 = aliases · 시드 entries 의 name/aliases). 원천에 없는 언어 칸만 새로 채운다.
- 부위 · 고민: 원천에 한국어만 있으면 6개 언어 표기를 새로 채운다 — 그 나라 피부과 · 미용 클리닉 상담에서 실제로 쓰는 말로. 새로 채운 칸은 `"made": "worker"` 로 표시한다(원천 표기와 구분).
- 번체(zh-Hant · yue)는 번체로 쓴다(간체 금지).

## 파일 형식 (`para/projects/summer-star/interpret-pwa/eval/tuning/lexicon.json`)
```json
{
  "_doc": "2차 튜닝 공통 단어집 — 낱말 하나 = 한 줄 · 테스트 때 실행기가 엔진 형식으로 뽑는다",
  "version": "lexicon-1",
  "sources": { "names_by_lang": "...", "seed": {"repo":"interpret-pwa","path":"back/seed/glossary.json","sha":"56e43a0...","version":"2026-11-16.11"}, "areas": "상담 부위 표준 49 (비공개 자료, 이름만)", "concerns": "<찾은 경로>" },
  "langs": ["ko","zh","zh-Hant","yue","ja","en","th"],
  "terms": [
    {"id":"...", "type":"시술명|부위|고민", "ko":"대표명", "ko_aliases":[],
     "names": {"zh":{"name":"...","aliases":[],"made":"source|worker"}, "...": {}},
     "from": ["names_by_lang","seed","areas","concerns"]}
  ]
}
```
- `id` 는 영문 소문자 · 숫자 · 하이픈.
- 빈 칸 금지 — 7개 언어 모두 name 이 있어야 한다.
- 같은 ko 가 두 번 나오면 안 된다.

## 검사 (끝나기 전에 직접 돌려 보고 결과를 보고에)
- 종류별 개수 · 언어별 빈 칸 0 · ko 중복 0 · id 중복 0.
- names-by-lang 의 정답 표기가 lexicon 에 빠짐없이 들어갔는지(240 이름 × 언어).
- 시드 proper 74 가 모두 들어갔는지.
- zh-Hant · yue 칸에 간체 전용 글자가 없는지(OpenCC 같은 도구로 확인 가능하면).
- 엔진 크기 참고 계산: (a) 원문 언어별 인식 목록을 줄바꿈으로 이었을 때 글자 수(DeepL spoken terms 한도 300자 대비) (b) Soniox 언어쌍별 context 크기 근사(terms + translation_terms JSON 글자 수, 문서 한도 약 1만 자 대비). 넘치면 숫자만 보고하고 줄이지 않는다.

## 하지 말 것
- 커밋 · 푸시 금지. interpret-pwa 레포는 `git show` 로만 읽는다(체크아웃 · 수정 금지).
- 비공개 상담 자료에서 부위 이름 49개 외에 아무것도 옮기지 않는다. 키 · 개인 정보 금지(공개 레포).
- 실행기 · 다른 eval 파일 · 아티팩트는 건드리지 않는다.
- 모든 보고는 한국어.

## 끝나면
`orchestration/work/tongky/lexicon-report.md` 에 보고(종류별 개수 · 원천별 개수 · worker 가 새로 채운 칸 수 · 검사 결과 · 크기 계산) 후 worker_done.
