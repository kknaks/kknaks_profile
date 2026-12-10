# 발주서 — 통키 평가 보고서 그림 16장 (Codex)

## 목표
docx 보고서에 넣을 그림 16장을 **같은 보고서 톤**으로 만든다. 그림은 데이터에서 코드로 그린다(손으로 숫자 넣기 금지).

## 위치 (eval/ = `para/projects/summer-star/interpret-pwa/eval/`)
- 출력: `eval/report/figures/figNN-<이름>.png` (16장) + `eval/report/figures/figures.md`(그림 번호 · 파일 · 캡션 한 줄 · 쓴 데이터) + 다 끝나면 빈 파일 `eval/report/figures/DONE`
- 그리는 코드: `eval/report/scripts/figures.py` 하나(다시 돌리면 같은 그림이 나오게). 실행 python 은 `eval/scripts/.venv/bin/python` 을 쓰고 없는 패키지(matplotlib 등)는 그 venv 에 설치해도 된다.

## 데이터 (읽기 전용)
- **숫자 정본**: `eval/report/facts.json` — 설정 6개(S1 Soniox 1차 · S3 Soniox 튜닝 · D1 DeepL 1차 · D2 DeepL 튜닝1 · D3 DeepL 튜닝2 · G1 GPT 1차) × split(all 174 · check 87 · select 87) 지표, 쌍별 · 방향별 지표, 이름별 나아짐/나빠짐, 1차 놓친 시술명 Top 20, 비용 합계.
- **분포(히스토그램용 · 히트맵 원자료)**: `eval/report/scripts/r2data.json` — rows[] = 문장 × 쌍, `e[설정]` 에 `f`(첫 반응 ms) · `c`(완료 ms) · `m`(뜻 판정) · `stg`(DeepL 튜닝2 단계 ms [받아쓰기, 번역]) 등.
- 1차 실패 원인(인식/번역): `eval/tuning/survey-1-data.json` 의 `A_names`(엔진 × 쌍 · cause 칸) — 구조를 읽고 쓴다.
- 흐름 설명: 아티팩트 3탭과 같은 `orchestration/work/tongky/eval-plan.html` `<section id="p3">`(4 실측→측정 플로우).

## 보고서 톤 (16장 모두 같게)
- 흰 바탕 · 회색 가는 격자 · 축선 최소 · 위 · 오른쪽 테두리 없음. 그림 안 제목 없음(캡션은 문서에서) — 축 이름과 범례만.
- 글꼴: 한글 되는 산세리프 하나로 통일(macOS `Apple SD Gothic Neo` 또는 설치된 `Noto Sans KR`). 글자 크기 본문 9pt · 축 눈금 8pt.
- 크기: 가로 16cm(문서 본문 폭) · 300 dpi PNG · 세로는 그림마다 알맞게.
- 색(엔진 = 색상, 1차/2차 = 진하기): Soniox `#2a78d6` · DeepL `#1baf7a` · GPT `#eb6834`. **1차 = 같은 색 45% 투명도(또는 속 빈 점), 2차(튜닝) = 진한 원색.** DeepL 튜닝1 · 튜닝2 는 같은 초록에 무늬(빗금) 또는 점 모양으로 구분. 판정 색: 맞음 `#184f95` · 부분 `#5598e7` · 틀림 `#b7d3f6` · 번역 없음 `#c3c2b7`. 히트맵은 파랑 한 색 순차(옅음 → 진함).
- 설정 이름은 그대로: 「Soniox 1차 · Soniox 튜닝 · DeepL 1차 · DeepL 튜닝1 · DeepL 튜닝2 · GPT 1차」. 원 숫자 기호(①②③) 쓰지 않는다.
- 숫자 표기: 비율 %(정수) · 지연 초(소수 1~2자리) · 비용 $.
- 값 라벨은 필요한 곳만(막대 끝 값 정도). 범례는 2개 이상 계열일 때 위쪽 한 줄.

## 그림 목록 (번호 · 파일 이름 고정 — 글 쪽이 이 번호로 부른다)
| 번호 | 파일 | 내용 | 데이터 |
|---|---|---|---|
| 01 | fig01-flow-experiment | 실험 전체 흐름도: 평가 문장 174 → 정답 번역 6개 언어 → 음성 1,218 → 1차 실측(사전 끔, 3엔진) → 채점(기계 + LLM) → 1차 분석 → 튜닝 설계(프롬프트 · 단어집) → 2차 실측(3조건) → 채점 → 비교 | facts.eval_set |
| 02 | fig02-flow-measure | 실측 → 측정 흐름: 음성 0.1초 조각 실시간 송신(+끝 무음 2초) → 엔진 3개 동시 연결 → 시각 기록(첫 조각 · 첫 결과 · 말 끝 · 마지막 확정) → 기록지 → 기계 채점(시술명 · 수치 · 지연 · 비용) / LLM 채점(뜻 · 부정 · 누락 · 추가 · 시술명) → 집계 | eval-plan.html |
| 03 | fig03-accuracy-latency | 산점도: x 완료 지연 중앙값(초) · y 뜻 맞음(%) · 점 6개(1차 속 빈 점 · 2차 채운 점) · 같은 엔진 1차 → 2차 화살표 · 점 옆 이름 | facts.by_setting.all |
| 04 | fig04-heatmap-meaning | 히트맵 12쌍 × 설정 6 — 칸 = 뜻 맞음 % (칸에 숫자), 미지원 칸은 회색 「미지원」 | facts.by_pair |
| 05 | fig05-r1-verdict | 1차 3엔진 뜻 판정 구성 누적 가로 막대(맞음 · 부분 · 틀림 · 번역 없음, 100%) | facts.by_setting.all (S1 · D1 · G1) |
| 06 | fig06-r1-errors | 1차 오류 유형 건수 묶음 막대(누락 · 추가 · 부정 뒤집힘 · 번역 없음) × 3엔진 | 같음 |
| 07 | fig07-r1-names | 1차 시술명 정확도 기계 vs LLM — 엔진 3 × 2 묶음 막대 | 같음 |
| 08 | fig08-r1-latency | 1차 지연 히스토그램 2단(왼 첫 반응 · 오른 완료) × 엔진 3줄(small multiples · 같은 x축) · 중앙값 점선 | r2data (S1 · D1 · G1) |
| 09 | fig09-r1-cost | 1차 회당 비용 막대(Soniox 실제 · GPT 예상 · DeepL 단가 미정 표시) | facts |
| 10 | fig10-r1-missed-names | 1차에서 자주 놓친 시술명 Top 20 — 이름 × 엔진 3 점 그래프(틀림 + 빠짐 횟수) | facts.name_top_missed_round1 |
| 11 | fig11-r1-cause | 1차 시술명 실패 원인 — 방향(ko→X · X→ko) × 엔진(Soniox · DeepL) 「인식 틀림 / 번역 틀림」 비율 누적 막대 | survey-1-data.json A_names |
| 12 | fig12-r2-change | 1차 → 2차 변화: 엔진별(Soniox 1차→튜닝, DeepL 1차→튜닝1 · 튜닝2) 지표 4개(뜻 맞음 · 시술명 LLM · 시술명 기계 · 수치) 묶음 막대, 확인하는 쪽 87 기준 | facts.by_setting.check |
| 13 | fig13-r2-latency | 2차 포함 지연 히스토그램: 설정 6줄 × (첫 반응 · 완료) 2단 · 중앙값 점선 | r2data |
| 14 | fig14-r2-deepl-stage | DeepL 튜닝2 단계별 지연 히스토그램(받아쓰기 확정 · 번역 응답) | r2data stg |
| 15 | fig15-r2-name-changes | 이름별 나아짐 / 나빠짐 — 설정 3개(Soniox 튜닝 · DeepL 튜닝1 · 튜닝2) 각각 나아진 이름 Top 10(오른쪽) · 나빠진 이름 Top 10(왼쪽) 발산 막대 | facts.name_changes |
| 16 | fig16-r2-names-pair | 언어쌍별 시술명(LLM) 1차 → 2차 덤벨 그래프 — 12쌍 × 엔진(Soniox · DeepL 튜닝1 · 튜닝2), 미지원 쌍은 빈칸 | facts.by_pair |

## 검사 (끝나기 전에)
- 16장 모두 생성 · 같은 글꼴 · 한글 깨짐 없음(□ 없음) · 300 dpi · 가로 16cm.
- 그림 숫자를 facts.json 과 대조(그림마다 대표 값 2~3개) — figures.md 에 「대조한 값」 적기.
- 그림을 직접 열어 보고(이미지 보기) 글자 겹침 · 잘림 · 범례 가림 없는지 확인.

## 하지 말 것
- facts.json · r2data.json · 결과 · data 파일 수정 금지. 숫자를 손으로 넣지 않는다.
- 유료 API 호출 금지. 커밋 · 푸시 금지. 공개 레포 — 개인 정보 · 키 금지.
- 모든 글자(축 · 범례 · 캡션)는 한국어(엔진 · 모델 이름만 영어).

## 끝나면
figures.md 와 DONE 을 쓰고 보고(그림 16 · 대조 결과 · 바꾼 점)를 `orchestration/work/tongky/report-figures-report.md` 에 쓴 뒤 worker_done.
