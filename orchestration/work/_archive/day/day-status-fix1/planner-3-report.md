# planner-3 결과 보고 — SPEC 개정 3(D 문진 /q v2) · Delivery D

## 상태: done

| 항목 | 값 |
|---|---|
| SPEC PR | mediness#987(draft · 미머지) · head `d7a93202` |
| 커밋 | `455bd83d` 고침 22 본문 · `2e8c32ac` dialOptions `region`(코디 추가) · `d7a93202` prod 약관 2개(OQ-D97 닫음) + Delivery D 30-work · log |
| lint `--strict` | 0 error(products/day 0) · pre-commit 통과 |
| Issue | **CENTURION_DAY#357**(D) · L2 · **contract v2**(v1 발행 직후 코디 `region` 추가 → Scope Delta) · digest `sha256:aa1a482e4fd2fd063a7e5e0713a8c9c105504b701e5cd74fce7b413f26ed241b` · receipt(kknaksss · 위임) 적용 → `plan-approved` · 라벨 `delivery-plan:approved` · `execution-plan:ready` · `spec-baseline:ready`(CLI 판정 — main 007 stable · 계약 원천 = #987 미머지 · A #352 와 같음) · next `implement-and-open-code-pr` |
| json | `delivery/gen_d.py` · `d-questionnaire-{request,plan,apply}-v1/v2.json` · `-approval-v1/v2.json` · `-apply-v2-approved.json`(v1 승인 적용은 Issue 생성 직후라 conflict — v2 로 대체) |

## 대조표 (지시 항목 ↔ SPEC-007 자리)

| 지시 | 자리 |
|---|---|
| 쪽 구성 · n/4 | §3 새 절 「고객 문진 웹 v2 — 고침 22」 쪽 표 · §3 「고객 문진 웹」 「단계 · 화면」 행 취소선 → 고침 22 |
| 질문 쪽 묶음 · 못 묶은 질문 | 같은 절 「질문 → 쪽 묶음」 표(KOS DEMO 한국어 원문 15개 그대로 · 표 밖 = 시술 정보 끝) · 쪽 머리(`basic` · KOS 쪽 제목 ` >> ` 앞 · 뒤 설명 보임 — 고침 10 ⑤ ② 가리킴) |
| 부품 | 같은 절 「부품」 표 — 카드 없음 · 1/2/3열 · 보충 글 같은 줄 · 「없음」 · 메신저 줄(고침 10 ⑤ ① 가리킴) · SNS 아이콘 에셋 · 달력 · 국가번호 1:2 + **`dialOptions[].region` · 외국어 나라 이름 = Intl** · 머리 언어 · CSP |
| 필수 화면만 | 「필수」 문단 |
| 이메일 → 양식 답 | 「이메일」 문단(서버 스키마 무변경 · 양식에 없으면 안 보냄 OQ-D99) |
| 약관 = KOS 대로 | 「약관」 문단 — DEMO 1 · **prod 명동점 2**(개인정보 필수 · 마케팅 선택 · 본문 없이 link + 언어별 제목) · 케이스 1개 · 2개 두 줄 |
| 글자 키 | 「글자」 표 3키(`email` · `select` · `namePassport` · 시안 값) · §3 「글자」 행에 덧붙임 |
| 케이스 | 케이스 매트릭스 (고침 22) 14줄 |
| 그 밖 | Rule 22 · 시안과 다른 곳 2행 · OQ-D97(닫음) ~ D100 · 20-spec · log |

## 알아 둘 것 (frontend 와 맞출 것)

1. **쪽 머리 설명**: 시안 `pageHead` 가 ` >> ` 뒤 설명을 머리 아래에 보인다 → 고침 10 ⑤ ② 「뒤 설명 버림」을 시안대로 바꿔 적었다.
2. **묶음 기준**: 시안은 제목 표 밖 질문을 KOS 쪽 번호로 배정하지만, 결정 ④를 따라 「시술 정보 쪽 끝」으로 적었다(시안과 다른 곳 행).
3. 건강 질문 제목은 KOS 원문 그대로 적었다(「임신 / 수유 중이신가요?」 · 「켈로이드 체질이신가요?」 · 「지혈 장애가 있으신가요?」 · 「상담 시 통역이 필요하신가요?」).
4. OQ-D100(여권 안내 ↔ KOS 여권 성/이름 칸): 기본값 = 안내 글자만 · 값은 `name` 으로.
5. Issue A2 실물은 DEMO(약관 1개)에서 돈다 — 약관 2개 화면은 prod 첫 문진에서 본다.
