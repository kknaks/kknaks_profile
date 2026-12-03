# SPEC-001 2회차 검수 리포트

- 대상: `SPEC-001-textbook-format.md`
- 기준: `_RESUME.md` §2 결정 · `baseline-toc.md` · `textbook-v1-write-brief.md` §6 · 1회차 `review-spec-001.md`
- 판정: **FAIL**
- 요약: FAIL 2 · WARN 3 · PASS 5

## 1회차 지적 추적

| 1회차 | 2회차 상태 | 근거 |
|---|---|---|
| F01 C08 검사 단위 | 해소 | `SPEC-001-textbook-format.md:425`에서 ①~⑥ 칸 · ⑦~⑧ 소제목 · 출처를 분리했다. 다만 새 오탐은 F02로 적었다. |
| F02 C07 적응증 갈래 | 해소 | `SPEC-001-textbook-format.md:277`, `SPEC-001-textbook-format.md:424`에서 두 갈래를 따로 검사하고 `해당 없음`과 라벨 혼용을 막았다. |
| F03 각주 키 정규식 | 해소 | `SPEC-001-textbook-format.md:167-176`, `SPEC-001-textbook-format.md:429-430`에서 로컬 키와 비교표 재사용 키를 분리했다. |
| F04 C18 층 이름 | 해소 | `SPEC-001-textbook-format.md:437`, `SPEC-001-textbook-format.md:463`에서 기계 검사의 한계를 밝히고 열두 이름만 규칙을 R03 필수 검수로 넘겼다. |
| F05 `_shared` 계약 | **부분 해소 · 회귀 있음** | `SPEC-001-textbook-format.md:303`, `SPEC-001-textbook-format.md:411`, `SPEC-001-textbook-format.md:441`, `SPEC-001-textbook-format.md:490`에 본문·검사·완료 경로를 넣었지만 C04·C06 대상이 다시 충돌한다. F01에 적었다. |
| W01 `title` · `hub` | 해소 · 잔여 모호성 있음 | `_RESUME.md:43` D14와 `SPEC-001-textbook-format.md:114-117`, `SPEC-001-textbook-format.md:476`에 규칙을 넣었다. 잔여 모호성은 W01·W02에 적었다. |
| W02 front matter 제목 검사 | 해소 | `SPEC-001-textbook-format.md:409-410`, `SPEC-001-textbook-format.md:431-432`에서 `title` 값을 C14·C15 대상으로 넣었다. |
| W03 URL 제외 | 해소 | `SPEC-001-textbook-format.md:409`에서 링크 경로·URL만 치환한 뒤 나머지 문자열을 검사하도록 순서를 정했다. |
| W04 SPEC 자체 개조식 | 해소 | `SPEC-001-textbook-format.md:3-6`, `SPEC-001-textbook-format.md:181-186`, `SPEC-001-textbook-format.md:485-488`이 `- ` 개조식으로 정리됐고, 제목·표·코드 외 비개조식 줄은 찾지 못했다. |

## FAIL

### F01 · `_shared/index.md`는 front matter 전용인데 C04·C06 검사 대상이다

- 위치: `SPEC-001-textbook-format.md:99`, `SPEC-001-textbook-format.md:303`, `SPEC-001-textbook-format.md:411`, `SPEC-001-textbook-format.md:421`, `SPEC-001-textbook-format.md:423`
- 무엇: `_shared/index.md`는 front matter만 두도록 정했지만 `_shared` 검사 목록은 `index.md`에도 C04와 C06을 건다. C04는 부록 파일 이름을 `a-<슬러그>.md` · `c-<슬러그>.md`와 대조하고 파일 이름 id가 front matter id와 같아야 한다고 하므로 `index.md`를 처리할 규칙이 없다. C06은 `kind: 부록` 파일에 `###` 제목 1개 이상과 마지막 `### 출처`를 요구하므로 front matter만 있는 `_shared/index.md`는 반드시 실패한다. 부록 A·C도 파일 접두사는 소문자 `a`·`c`, front matter id는 대문자 `A`·`C`인데 C04는 이 대응과 `<슬러그>` 정규식을 정하지 않았다.
- 근거: `_RESUME.md:42` D13-⑤·⑥은 부록 형식과 담당을 정했고, write-brief §6은 기계 검사를 정규식·문자열 수준으로 구현하도록 요구한다. 한 파일에 “본문을 비운다”와 “제목이 있어야 한다”를 동시에 적용할 수 없다.
- 고칠 방향: `book/_shared/index.md`는 C04·C06 대상에서 명시적으로 뺀다. C04는 부록 A·C에 대해 `^(?P<prefix>[ac])-(?P<slug>[a-z][a-z0-9]*(?:-[a-z0-9]+)*)\.md$` 같은 실행 가능한 정규식과 `prefix.upper() == front matter id` 조건을 따로 적는다.

### F02 · C08은 출처가 전부 「확인 필요」인 유효 항을 실패시킨다

- 위치: `SPEC-001-textbook-format.md:150`, `SPEC-001-textbook-format.md:195-202`, `SPEC-001-textbook-format.md:425`
- 무엇: 확인하지 못한 사실은 각주 없이 `〔확인 필요: …〕`로 남길 수 있다. 따라서 모든 칸이 확인 필요 표기인 항은 규격상 가능하고, 이때 정의할 각주가 없다. C08은 `### 출처` 아래 각주 정의 1개 이상을 무조건 요구하므로 이런 항을 오탐한다.
- 근거: `_RESUME.md:36` D7은 확인 못 한 내용을 지어내지 말고 「확인 필요」로 남기도록 결정했다. write-brief §6도 확인 필요 줄을 각주 검사 예외로 명시한다.
- 고칠 방향: C08은 `### 출처` 제목의 존재만 C05로 확인하고, 항에서 각주를 사용한 경우에만 정의가 있어야 한다고 적는다. 사용·정의 짝은 C12가 이미 검사하므로 C08의 “각주 정의 줄 1개 이상” 조건을 없애거나, 각주 사용이 하나 이상일 때만 적용한다.

## WARN

### W01 · `title`의 baseline 토큰 추출에 1-0과 `?` 표기 예외가 없다

- 위치: `SPEC-001-textbook-format.md:90`, `SPEC-001-textbook-format.md:114`, `SPEC-001-textbook-format.md:410`, `baseline-toc.md:22-24`, `baseline-toc.md:30`, `baseline-toc.md:32`
- 무엇: `title`은 baseline의 `[제품]`·`[시술]` 뒤 이름 토큰 그대로라고 했지만 1-0 약 항에는 `[제품]` 표지가 없고, baseline의 일부 이름 뒤에는 분류 확인용 `` `?` ``가 붙는다. `?`를 이름 토큰에 포함하면 C14가 제목을 실패시키고, 제외하면 “그대로”의 범위를 집필자마다 다르게 해석할 수 있다.
- 근거: `_RESUME.md:42` D13-⑮은 1-0의 kind만 제품으로 정했고, `baseline-toc.md:15`는 `?`가 이름이 아니라 분류 확인 표지임을 밝힌다. 표기 변경 요구는 이번 재검수 계약상 WARN이다.
- 고칠 방향: 표기 틀은 바꾸지 않고 `1-0 title = 약`, baseline의 백틱 `?`는 title에서 제외한다는 두 예외를 문자열 규칙으로 추가한다.

### W02 · `hub`의 순서 정책은 D14에 없는 새 정책이다

- 위치: `_RESUME.md:43`, `SPEC-001-textbook-format.md:117`, `SPEC-001-textbook-format.md:476`
- 무엇: D14는 `hub`를 procedure code와 product name의 합집합으로 정했지만, SPEC은 코드 먼저 · 각 무리 안은 매핑 순서로 정하고 순서가 다르면 R16 WARN으로 판정한다. 합집합에는 중복 제거 근거가 있지만 출력 순서는 결정에 없다.
- 근거: write-brief §1·§8은 결정에 없는 규칙을 새로 만들지 말고 필요한 결정은 §11에 남기도록 요구한다.
- 고칠 방향: K1 결정에 정렬 순서를 추가하거나, 순서를 내용 정합과 무관한 직렬화 세부로 명시하고 R16의 순서 WARN을 없앤다. 이미 시작된 front matter 표기 자체는 바꾸지 않는다.

### W03 · C13 금지 도메인 검사의 대소문자 처리 방식이 없다

- 위치: `SPEC-001-textbook-format.md:430`
- 무엇: 금지 도메인 정규식은 소문자만 나열하고 대소문자 무시 플래그나 URL host 소문자 정규화를 정하지 않았다. `HTTPS://YOUTUBE.COM/...`처럼 대문자가 섞인 동일 도메인을 구현에 따라 놓칠 수 있다.
- 근거: `_RESUME.md:36`, `_RESUME.md:42` D7·D13-⑩은 블로그·SNS·동영상을 금지 출처로 정했다. 도메인 이름은 대소문자를 구분하지 않는다.
- 고칠 방향: URL을 파싱해 host를 소문자로 바꾼 뒤 금지 목록과 대조하거나 C13 정규식에 대소문자 무시 조건을 명시한다.

## PASS

### P01 · write-brief §6의 필수 11절이 모두 있다

- 위치: `SPEC-001-textbook-format.md:35`, `SPEC-001-textbook-format.md:43`, `SPEC-001-textbook-format.md:102`, `SPEC-001-textbook-format.md:246`, `SPEC-001-textbook-format.md:285`, `SPEC-001-textbook-format.md:359`, `SPEC-001-textbook-format.md:375`, `SPEC-001-textbook-format.md:401`, `SPEC-001-textbook-format.md:452`, `SPEC-001-textbook-format.md:483`, `SPEC-001-textbook-format.md:493`
- 근거: `textbook-v1-write-brief.md:40-58`.
- 결과: 범위·독자부터 정할 것까지 11절이 지정 순서로 모두 있다.

### P02 · 8칸 제목은 결정과 글자까지 같다

- 위치: `SPEC-001-textbook-format.md:132-144`
- 근거: `_RESUME.md:34` D5.
- 결과: 8칸 이름·순서·가운뎃점 표기가 결정과 일치한다.

### P03 · K1 · 항 배정 결정이 SPEC에 연결됐다

- 위치: `_RESUME.md:43`, `SPEC-001-textbook-format.md:28`, `SPEC-001-textbook-format.md:114-117`, `SPEC-001-textbook-format.md:336`, `SPEC-001-textbook-format.md:476`, `SPEC-001-textbook-format.md:495-497`
- 결과: 1회차 W01의 핵심인 title·hub·복수 항 배정은 D14에 근거를 두고 본문·검수·정할 것에 추적된다. W02의 출력 순서만 별도 주의점이다.

### P04 · SPEC 자체는 개조식·평서이며 실제 의문문이 없다

- 위치: `SPEC-001-textbook-format.md:1-516`
- 근거: `textbook-v1-write-brief.md:38`.
- 결과: 제목·표·코드 블록을 제외한 내용 줄은 `- ` 개조식이다. `?`는 baseline 확인 표지·정규식·금지 예시에만 있고 질문형 문장은 없다.

### P05 · 예시에 출처 없는 실제 시술 사실이 없다

- 위치: `SPEC-001-textbook-format.md:134-144`, `SPEC-001-textbook-format.md:170-174`, `SPEC-001-textbook-format.md:197-200`, `SPEC-001-textbook-format.md:214-226`, `SPEC-001-textbook-format.md:267-274`, `SPEC-001-textbook-format.md:313-320`, `SPEC-001-textbook-format.md:329-333`, `SPEC-001-textbook-format.md:350-352`, `SPEC-001-textbook-format.md:383-392`
- 근거: `textbook-v1-write-brief.md:60`.
- 결과: 예시는 자리표시와 결정·baseline의 분류 이름만 쓰며, 출처 없는 효과·수치·금기 같은 실제 시술 사실은 없다.

## 최종 결론

- 판정은 **FAIL**이다. 1회차 F01~F04와 W02~W04는 해소됐고 W01도 D14로 핵심이 닫혔지만, `_shared/index.md`의 C04·C06 충돌과 C08의 확인 필요 오탐이 남았다.
- 먼저 F01에서 `_shared/index.md` 검사 대상을 바로잡고 부록 파일 이름 조건을 실행 가능한 문자열로 만든 뒤, F02에서 출처 정의 조건을 조건부로 바꿔야 한다.
- 이후 `_shared/index.md` 통과 fixture, `a-*.md`·`c-*.md` 이름 실패 fixture, 각주 0개이면서 모든 칸이 확인 필요인 항의 통과 fixture를 추가해 재검수한다.
