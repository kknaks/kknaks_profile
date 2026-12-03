# SPEC-001 3회차 좁은 재검수 리포트

- 대상: `SPEC-001-textbook-format.md`
- 범위: 2회차 `review-spec-001-r2.md`의 F01 · F02 · W01 · W03 수정 여부 · W02 순서 WARN 제거 여부 · 수정부 인접 회귀
- 기준: `_RESUME.md` §2 결정 · `baseline-toc.md` · `textbook-v1-write-brief.md` §6
- 판정: **PASS**
- 요약: FAIL 0 · WARN 0 · PASS 5

## PASS

### P01 · 2회차 F01 `_shared/index.md`와 C04·C06 충돌이 해소됐다

- 위치: `SPEC-001-textbook-format.md:99`, `SPEC-001-textbook-format.md:303`, `SPEC-001-textbook-format.md:411-412`, `SPEC-001-textbook-format.md:421`, `SPEC-001-textbook-format.md:423`
- 무엇: `_shared/index.md`는 front matter 전용으로 유지하면서 C04·C06 대상에서 명시적으로 빠졌다. 부록 A·C는 실행 가능한 파일 이름 정규식과 `prefix.upper() = id` 조건을 갖고, 이름·id 불일치 실패 fixture도 요구한다.
- 근거: `_RESUME.md:42` D13-⑤·⑥ · `baseline-toc.md:36` 부록 A·B·C · write-brief §6의 기계 검사 가능성 요구.
- 고칠 방향: 추가 수정 없음.

### P02 · 2회차 F02 C08의 「확인 필요」 오탐이 해소됐다

- 위치: `SPEC-001-textbook-format.md:195-202`, `SPEC-001-textbook-format.md:412`, `SPEC-001-textbook-format.md:422`, `SPEC-001-textbook-format.md:425`, `SPEC-001-textbook-format.md:429`
- 무엇: C08은 `### 출처` 아래를 검사하지 않고, 제목 존재는 C05, 각주 사용·정의 짝은 C12가 맡는다. 각주 0개이고 모든 칸이 확인 필요인 항도 통과한다고 명시하고 fixture까지 요구했다.
- 근거: `_RESUME.md:36` D7 · `textbook-v1-write-brief.md:48-49`, `textbook-v1-write-brief.md:55`의 확인 필요 각주 예외.
- 고칠 방향: 추가 수정 없음.

### P03 · 2회차 W01 `title`의 1-0·확인 표지 예외가 닫혔다

- 위치: `SPEC-001-textbook-format.md:90`, `SPEC-001-textbook-format.md:114`, `baseline-toc.md:15`, `baseline-toc.md:22-24`, `baseline-toc.md:30`, `baseline-toc.md:32`
- 무엇: `1-0 title = 약`과 baseline의 백틱 `?` 확인 표지를 title에서 제외한다는 두 예외가 정확한 문자열로 추가됐다. C14가 확인 표지를 의문문으로 오인할 여지도 없어졌다.
- 근거: `_RESUME.md:42` D13-⑮ · `_RESUME.md:43` D14 · baseline §1의 `?` 정의.
- 고칠 방향: 추가 수정 없음.

### P04 · 2회차 W03 금지 도메인 대소문자 미탐이 해소됐다

- 위치: `SPEC-001-textbook-format.md:412`, `SPEC-001-textbook-format.md:430`
- 무엇: C13은 `loc`을 소문자로 바꾸거나 대소문자 무시로 검사하도록 정했고, 대문자가 섞인 금지 도메인의 실패 fixture도 요구한다.
- 근거: `_RESUME.md:36` D7 · `_RESUME.md:42` D13-⑩.
- 고칠 방향: 추가 수정 없음.

### P05 · 2회차 W02의 `hub` 순서 WARN이 제거됐고 인접 회귀가 없다

- 위치: `SPEC-001-textbook-format.md:117`, `SPEC-001-textbook-format.md:420`, `SPEC-001-textbook-format.md:476`
- 무엇: 순서는 권장 직렬화 세부이며 내용 정합·검사·검수 대상이 아니라고 분리했다. C03은 PRC 형식만, R16은 title과 hub 합집합 값만 판정하고 순서 WARN 열은 비어 있다. D14의 합집합 결정과 충돌하지 않는다.
- 근거: `_RESUME.md:43` D14.
- 고칠 방향: 추가 수정 없음.

## 인접 회귀 확인

- `SPEC-001-textbook-format.md:411-425`에서 `_shared/index.md` 예외, 부록 이름 검사, C08 책임 분리가 서로 일치한다.
- `SPEC-001-textbook-format.md:114-117`, `SPEC-001-textbook-format.md:420`, `SPEC-001-textbook-format.md:430`, `SPEC-001-textbook-format.md:476`에서 title·hub·금지 출처 규칙과 기계 검사·수동 검수 책임이 일치한다.
- 이번 3회차는 브리프 지시대로 위 수정부와 주변만 검수했다. 2회차에서 PASS였던 전체 11절 · 8칸 문자열 · SPEC 전체 어투 · 전체 예시는 다시 전수 검사하지 않았다.

## 최종 결론

- 판정은 **PASS**다.
- 2회차 F01 · F02 · W01 · W03은 모두 해소됐고, W02 순서 WARN도 제거됐다.
- 수정부 주변에서 새 결정 위반 · 구현 불가 · 빠진 절 · 병렬 해석 차이는 찾지 못했다.
