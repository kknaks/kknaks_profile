# SPEC-001 검수 리포트

- 대상: `SPEC-001-textbook-format.md`
- 기준: `_RESUME.md` §2 결정 · `baseline-toc.md` · `textbook-v1-write-brief.md` §6
- 판정: **FAIL**
- 요약: FAIL 5 · WARN 4 · PASS 5

## FAIL

### F01 · 빈 칸 검사 C08의 검사 단위가 규격 본문과 충돌한다

- 위치: `SPEC-001-textbook-format.md:417`
- 무엇: C08은 “9 제목 사이(`####` 사이 포함)마다 내용 줄 1개 이상”을 요구한다. 이를 문자 그대로 구현하면 `### ⑦ 부작용 · 금기` 바로 다음의 `#### 흔한 부작용`, `### ⑧ …` 바로 다음의 `#### 같이 받는 시술` 사이에 내용 줄이 없어서 정상 원고가 실패한다. `### 출처` 아래의 각주 정의도 `SPEC-001-textbook-format.md:403`에서 내용 줄 제외 대상으로 정의되어 있어, 출처 칸까지 검사 대상으로 해석하면 정상 원고가 다시 실패한다.
- 근거: `SPEC-001-textbook-format.md:130-148`은 8칸과 출처의 순서를 정하고, `SPEC-001-textbook-format.md:259-260`은 ⑦·⑧에서 첫 내용보다 고정 `####` 소제목이 먼저 오도록 정한다. write-brief §6은 정규식·문자열 수준으로 구현 가능한 검사를 요구한다.
- 고칠 방향: C08 대상을 “①~⑧ 각 `###` 칸”으로 한정하고, ⑦·⑧은 하위 `####`별 내용 줄을 검사하도록 분리한다. `### 출처`는 내용 줄 대신 각주 정의 1개 이상을 별도 조건으로 검사한다고 명시한다.

### F02 · ③ 적응증의 두 갈래별 필수 라벨을 C07이 보장하지 못한다

- 위치: `SPEC-001-textbook-format.md:255`, `SPEC-001-textbook-format.md:265-274`, `SPEC-001-textbook-format.md:416`
- 무엇: 본문 규칙과 예시는 `허가 적응증`과 `그 밖의 쓰임` 각각에 `고민`과 `부위`를 요구한다. C07은 각 묶음 아래 하위 줄 1개 이상과 ③ 전체에서 `고민`·`부위`가 각각 1개 이상인지만 검사한다. 따라서 허가 갈래에 `고민`만, 그 밖의 쓰임 갈래에 `부위`만 있어도 통과하는 미탐이 생긴다.
- 근거: `_RESUME.md:42` D13-⑦은 두 하위 갈래를 결정했고, SPEC의 칸별 규칙은 각 갈래의 모양을 고정했다. write-brief §6은 빠진 고정 표기를 기계로 잡도록 요구한다.
- 고칠 방향: 두 묶음의 범위를 따로 파싱해 각 범위마다 `고민`과 `부위`가 모두 있거나, 해당 갈래 전체를 하나의 `해당 없음` 줄로 닫도록 조건을 적는다.

### F03 · 각주 키 규칙과 각주 정의 정규식이 서로 다르다

- 위치: `SPEC-001-textbook-format.md:165`, `SPEC-001-textbook-format.md:174`, `SPEC-001-textbook-format.md:421-422`
- 무엇: 항 파일 각주 키는 `^[a-z][a-z0-9]*$`로 정했지만 각주 정의 정규식은 `[a-z0-9-]+`여서 숫자로 시작하거나 하이픈을 포함한 항 파일 키도 허용한다. C12·C13에도 항 파일 키의 좁은 정규식을 적용한다는 조건이 없어 잘못된 키가 통과한다.
- 근거: D7은 출처 표기의 일관성을 요구하고, write-brief §6은 정의 안 된 각주·안 쓴 각주와 표기 형식을 기계 검사 대상으로 요구한다. 하나의 파일 형식에 상충하는 정규식 두 개를 둘 수 없다.
- 고칠 방향: 항·기초·부록·index의 로컬 키는 `^[a-z][a-z0-9]*$`로 통일한다. 비교표에서 항 각주를 다시 쓰는 키만 `SPEC-001-textbook-format.md:430`의 별도 형식을 허용하고, 비교표의 새 로컬 출처도 로컬 키 형식을 적용한다.

### F04 · ②의 허용 층·구조 이름 제한을 C18이 일부만 검사한다

- 위치: `SPEC-001-textbook-format.md:242`, `SPEC-001-textbook-format.md:254`, `SPEC-001-textbook-format.md:427`
- 무엇: 규격은 ②에서 열두 이름만 쓰도록 하지만 C18은 첫 내용 줄에 허용 이름 하나가 있는지만 본다. 첫 줄에 `진피`를 쓰고 다음 줄에 0-1에 없는 층 이름을 추가해도 통과하는 미탐이 생긴다.
- 근거: `_RESUME.md:42` D13-③은 ②의 이름 집합을 열두 개로 닫았다. 이 제한은 병렬 집필의 용어 일관성을 위한 결정이다.
- 고칠 방향: ② 전체 범위에서 층·구조를 나타내는 표기를 모두 검사할 수 있는 고정 표기나 사전을 정의한다. 자유문에서 이름 판별을 기계화하기 어렵다면 C18은 “첫 줄에 하나 이상” 검사임을 명시하고, “열두 이름만” 위반은 R03의 필수 수동 검수로 분리해 기계 검사가 전부 보장하는 것처럼 쓰지 않는다.

### F05 · `_shared` 산출물의 index 검사·완료 경로가 정의되지 않았다

- 위치: `SPEC-001-textbook-format.md:77`, `SPEC-001-textbook-format.md:97`, `SPEC-001-textbook-format.md:118`, `SPEC-001-textbook-format.md:300`, `SPEC-001-textbook-format.md:401`, `SPEC-001-textbook-format.md:428`, `SPEC-001-textbook-format.md:469-476`
- 무엇: 부록 A·C를 `_shared` 집필 워커가 쓴다고 정하고 `_shared/index.md` front matter도 정의했지만, C19는 모든 `index.md`를 대상으로 장의 `개요`·`절 구성`·`진료항목 배정`을 요구한다. `_shared/index.md` 본문 틀은 없고, 검사 명령과 완료 조건도 “장 폴더”만 설명한다. `_shared`를 C19에 넣으면 오탐이고 빼면 어떤 검사·완료 절차를 따르는지 빠진다.
- 근거: `_RESUME.md:42` D13-⑤·⑥은 부록 형식과 담당을 결정했다. write-brief §6은 0장·부록의 예외까지 SPEC에 담도록 요구한다.
- 고칠 방향: C19 대상을 숫자 장 폴더의 `index.md`로 제한한다. `_shared/index.md` 본문 틀, `check.py book/_shared` 적용 규칙, `_shared` 완료 조건을 별도로 적는다.

## WARN

### W01 · `title`과 `hub` 배정은 병렬 집필자가 다르게 해석할 수 있다

- 위치: `SPEC-001-textbook-format.md:84-90`, `SPEC-001-textbook-format.md:112-115`, `SPEC-001-textbook-format.md:369`
- 무엇: baseline의 한 셀에 제품·시술 코드가 여러 개 있고, D13-④는 집필자가 항을 나누거나 묶게 한다. 그런데 “baseline에 적힌 이름 그대로”의 추출 단위와 여러 PRC 코드·제품 이름을 각 항의 `hub`에 어떻게 배정하는지는 정하지 않았다.
- 근거: `baseline-toc.md:15-29`는 장 단위 묶음만 주고 항별 대응표는 주지 않는다. D13-④는 항 나눔 근거를 남기게 하지만 `hub` 배정 규칙까지 결정하지 않았다.
- 고칠 방향: `title`은 baseline 셀에서 어떤 토큰을 가져오는지 예시 없는 형식 규칙으로 정하고, `hub`는 D2 매핑의 어떤 필드로 항에 배정하는지 적는다. 결정이 필요한 부분이면 §11에 다시 연다.

### W02 · C14·C15가 렌더링되는 front matter 제목을 검사하지 않는다

- 위치: `SPEC-001-textbook-format.md:146`, `SPEC-001-textbook-format.md:357-369`, `SPEC-001-textbook-format.md:423-424`
- 무엇: 장·항 제목은 front matter에서 빌드되지만 C14·C15는 front matter 전체를 제외한다. 따라서 `title`에 의문문이나 금지 표현이 들어가도 기계 검사가 놓친다.
- 근거: D6은 교과서 전체의 평서·의문문 금지 결정이고, `SPEC-001-textbook-format.md:146`은 제목이 front matter에서 출력됨을 밝힌다.
- 고칠 방향: YAML 전체를 텍스트로 훑지 말고 렌더링되는 `title` 값만 C14·C15 대상으로 포함한다. baseline 그대로인 공식 제품명은 예외가 필요하면 정확한 값 목록으로 둔다.

### W03 · URL 제외 방식이 문자열 제거인지 줄 전체 제외인지 모호하다

- 위치: `SPEC-001-textbook-format.md:423-424`
- 무엇: C14·C15의 “URL을 뺀 모든 줄”이 URL 토큰만 제거한다는 뜻인지 URL이 든 줄 전체를 제외한다는 뜻인지 불명확하다. 줄 전체를 제외하면 본문 링크와 같은 줄의 의문문·광고어를 놓칠 수 있다.
- 근거: write-brief §6은 오탐을 피하면서도 의문문 0을 정규식 수준으로 구현하도록 요구한다.
- 고칠 방향: URL 정규식을 먼저 치환한 문자열에 C14·C15를 적용한다고 순서를 명시한다. 각주 정의 줄 전체 제외는 별도 예외로 유지한다.

### W04 · SPEC 자체의 개조식 범위가 소비 문서 규칙과 다르다

- 위치: `SPEC-001-textbook-format.md:3-5`, `SPEC-001-textbook-format.md:179-184`
- 무엇: SPEC 본문에는 인용문 형식의 설명과 번호 목록이 있다. 의미상 목록이라 읽을 수 있으나, SPEC이 정의한 엄격한 개조식 정규식 `^( {2})*- \S`를 SPEC 자체에도 적용하면 통과하지 않는다.
- 근거: `textbook-v1-write-brief.md:38`은 SPEC 문서 자체도 개조식·평서·의문문 0으로 쓰도록 요구한다.
- 고칠 방향: SPEC 자체의 “개조식”이 의미상 목록인지 `- ` 문자열 규칙까지 같은지 명시한다. 후자라면 상태 설명과 출처 우선순위도 `- ` 목록으로 바꾼다.

## PASS

### P01 · write-brief §6의 11개 절이 모두 있다

- 위치: `SPEC-001-textbook-format.md:33`, `SPEC-001-textbook-format.md:41`, `SPEC-001-textbook-format.md:100`, `SPEC-001-textbook-format.md:244`, `SPEC-001-textbook-format.md:282`, `SPEC-001-textbook-format.md:355`, `SPEC-001-textbook-format.md:371`, `SPEC-001-textbook-format.md:397`, `SPEC-001-textbook-format.md:439`, `SPEC-001-textbook-format.md:469`, `SPEC-001-textbook-format.md:478`
- 결과: 범위·독자부터 정할 것까지 필수 11절이 순서대로 모두 있다.

### P02 · 8칸 제목은 결정과 글자까지 같다

- 위치: `SPEC-001-textbook-format.md:130-142`
- 근거: `_RESUME.md:34` D5.
- 결과: `① 원리` · `② 닿는 층` · `③ 적응증` · `④ 성분 · 설계` · `⑤ 양의 단위` · `⑥ 효과` · `⑦ 부작용 · 금기` · `⑧ 같이 받는 · 같이 받으면 안 되는 시술`이 정확한 순서와 문자열로 있다.

### P03 · D13의 15개 닫힌 결정이 모두 추적된다

- 위치: `SPEC-001-textbook-format.md:481-499`
- 근거: `_RESUME.md:42` D13.
- 결과: ①~⑮ 각각의 반영 위치가 있고 본문에도 해당 규칙이 있다. 본 검수에서 결정과 정면으로 어긋나는 규칙은 찾지 못했다.

### P04 · 실제 의문문은 없다

- 위치: `SPEC-001-textbook-format.md:1-499`
- 결과: `?` 문자는 baseline의 확인 필요 표기, 정규식, 금지 예시로만 쓰였다. 질문형 문장은 찾지 못했다.

### P05 · 예시에 출처 없는 실제 시술 사실이 없다

- 위치: `SPEC-001-textbook-format.md:132-142`, `SPEC-001-textbook-format.md:168-172`, `SPEC-001-textbook-format.md:195-198`, `SPEC-001-textbook-format.md:212-224`, `SPEC-001-textbook-format.md:265-272`, `SPEC-001-textbook-format.md:310-317`, `SPEC-001-textbook-format.md:326-330`, `SPEC-001-textbook-format.md:346-348`, `SPEC-001-textbook-format.md:379-388`
- 결과: 예시는 `<…>` 자리표시와 결정·baseline에서 확정된 분류 이름만 쓴다. 출처 없는 제품 효과·수치·금기 같은 실제 시술 사실은 없다.

## 최종 결론

- 판정은 **FAIL**이다. F01~F05 가운데 하나라도 남으면 빌드 워커와 `_shared` 집필 워커가 동일한 규격을 안정적으로 구현할 수 없다.
- 우선 수정 순서는 C08 검사 단위 → C07 갈래별 라벨 → 각주 키 정규식 → C18 층 이름 검사 범위 → `_shared` 검사·완료 계약이다.
- 위 FAIL을 고친 뒤 C07·C08·C13·C18·C19에 각각 통과 1개와 실패 1개 이상의 fixture를 두고 다시 검수해야 한다.
