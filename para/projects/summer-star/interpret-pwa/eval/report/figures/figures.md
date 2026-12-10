# 통키 평가 보고서 그림

공통 규격: 흰 바탕 · Apple SD Gothic Neo · 본문 9pt · 눈금 8pt · 가로 16cm(1,889px) · 300dpi. 그림 안 제목 없이 축·범례·필요한 값만 표시한다.

재생성: 저장소 루트에서 `para/projects/summer-star/interpret-pwa/eval/scripts/.venv/bin/python para/projects/summer-star/interpret-pwa/eval/report/scripts/figures.py`.

숫자는 지정 정본·원자료에서 읽는다. 비율은 정수 반올림, 지연은 초, 비용은 달러다. LLM 채점·기계 채점으로 용어를 통일했다.

## 그림 01

- 파일: [fig01-flow-experiment.png](fig01-flow-experiment.png)
- 캡션: 평가 자료 준비부터 1·2차 비교까지의 실험 흐름.
- 쓴 데이터: facts.json → eval_set · settings
- 대조한 값: 평가 문장 174개 / 정답 번역 6개 언어 / 음성 1,218개

## 그림 02

- 파일: [fig02-flow-measure.png](fig02-flow-measure.png)
- 캡션: 같은 음성을 실시간으로 넣고 기록·채점·집계하는 과정.
- 쓴 데이터: eval-plan.html → p3 / 4. 실측 → 측정 플로우
- 대조한 값: 음성 조각 0.1초 / 끝 무음 2초 / 동시 엔진 3개
- 해석·처리: 시술명 LLM 채점은 브리프와 현재 facts.json 지표를 반영했다.

## 그림 03

- 파일: [fig03-accuracy-latency.png](fig03-accuracy-latency.png)
- 캡션: 전체 문장 기준 뜻 정확도와 완료 지연 중앙값.
- 쓴 데이터: facts.json → by_setting.all
- 대조한 값: Soniox 1차: 61% · 0.647초 / Soniox 튜닝: 77% · 0.647초 / DeepL 1차: 73% · 1.849초 / DeepL 튜닝2: 78% · 2.607초
- 해석·처리: 엔진별 지원 쌍 수가 다르므로 전체 평균의 비교 범위에 주의한다.

## 그림 04

- 파일: [fig04-heatmap-meaning.png](fig04-heatmap-meaning.png)
- 캡션: 언어쌍·설정별 뜻 맞음 비율.
- 쓴 데이터: facts.json → by_pair
- 대조한 값: 한국어 → 중국어 간체 / Soniox 1차: 49% / 한국어 → 광둥어 / DeepL 튜닝2: 72% / 한국어 → 광둥어 / DeepL 1차: 미지원

## 그림 05

- 파일: [fig05-r1-verdict.png](fig05-r1-verdict.png)
- 캡션: 1차 뜻 판정 구성과 번역 없음의 비중.
- 쓴 데이터: facts.json → by_setting.all + r2data.json → empty · m
- 대조한 값: GPT 번역 없음 149건 / GPT 틀림(빈 번역 제외) 190건 / Soniox 맞음 1266건
- 해석·처리: 번역 없음은 원자료에서 전부 틀림 판정에 포함되어 있으므로 틀림에서 빼서 표시했다. 분모는 지원하는 전체 칸 수다.

## 그림 06

- 파일: [fig06-r1-errors.png](fig06-r1-errors.png)
- 캡션: 1차 오류 유형별 발생 건수.
- 쓴 데이터: facts.json → by_setting.all
- 대조한 값: Soniox 1차 누락: 781건 / DeepL 1차 부정 뒤집힘: 2건 / GPT 1차 번역 없음: 149건
- 해석·처리: 오류 유형끼리는 중복될 수 있고 DeepL은 지원 쌍 수가 더 적다.

## 그림 07

- 파일: [fig07-r1-names.png](fig07-r1-names.png)
- 캡션: 1차 시술명 정확도의 기계·LLM 채점 비교.
- 쓴 데이터: facts.json → by_setting.all
- 대조한 값: Soniox 1차 names_machine_rate: 24% / Soniox 1차 names_llm_rate: 55% / DeepL 1차 names_llm_rate: 67%

## 그림 08

- 파일: [fig08-r1-latency.png](fig08-r1-latency.png)
- 캡션: 1차 엔진별 첫 반응·완료 지연 분포와 중앙값.
- 쓴 데이터: r2data.json → rows[].e[].f · c / facts.json 중앙값
- 대조한 값: Soniox 1차 첫 반응 중앙값 4.054초(2,088건) / GPT 1차 완료 중앙값 2.561초(1,939건) / DeepL 1차 완료 중앙값 1.849초(1,735건)
- 해석·처리: 전체 문장, 지원·정상 칸 중 지연이 있는 건. 첫 반응 0~12초(0.25초 구간), 완료 -0.5~6초(0.125초 구간). 상한 초과는 마지막 칸, 하한 미만은 첫 칸에 합산했다. 원자료는 바꾸지 않았으며 중앙값은 원자료 기준이다. 같은 열의 가로축·구간은 같고 세로축은 패널별 건수다. Soniox 1차 첫 반응: 하한 미만 0건 · 상한 초과 3건 / Soniox 1차 완료: 하한 미만 0건 · 상한 초과 0건 / DeepL 1차 첫 반응: 하한 미만 0건 · 상한 초과 0건 / DeepL 1차 완료: 하한 미만 0건 · 상한 초과 1건 / GPT 1차 첫 반응: 하한 미만 0건 · 상한 초과 7건 / GPT 1차 완료: 하한 미만 0건 · 상한 초과 73건

## 그림 09

- 파일: [fig09-r1-cost.png](fig09-r1-cost.png)
- 캡션: 1차 회당 비용: Soniox 실제 금액과 GPT 예상 금액.
- 쓴 데이터: facts.json → by_setting.all.cost_per_run_usd · cost_totals
- 대조한 값: Soniox $0.0005 / GPT $0.0077 / DeepL 단가 미정
- 해석·처리: 비용 정본의 회당 값은 소수 넷째 자리 반올림값이다. DeepL 미정은 0달러 막대로 그리지 않았다.

## 그림 10

- 파일: [fig10-r1-missed-names.png](fig10-r1-missed-names.png)
- 캡션: 1차에서 자주 놓친 시술명 20개의 엔진별 실패 횟수.
- 쓴 데이터: facts.json → name_top_missed_round1
- 대조한 값: 울쎄라 / Soniox: 33회 / 울쎄라 / DeepL: 29회 / 울쎄라 / GPT: 34회
- 해석·처리: 정본의 상위 20개 순서를 유지했다. 엔진별 지원 쌍 수가 다르다.

## 그림 11

- 파일: [fig11-r1-cause.png](fig11-r1-cause.png)
- 캡션: 1차 시술명 실패 중 인식·번역 오류의 방향별 구성.
- 쓴 데이터: survey-1-data.json → A_names[].cause
- 대조한 값: 한국어 → 외국어 / soniox: 인식 271건 · 번역 964건 / 한국어 → 외국어 / deepl: 인식 322건 · 번역 591건 / 외국어 → 한국어 / soniox: 인식 562건 · 번역 512건
- 해석·처리: 분모는 인식+번역 원인 건수. 원문표기없음·미상 101건 제외(각 행 [0, 0, 51, 50]). 동일 문장에 이름이 여러 개면 여러 건이다.

## 그림 12

- 파일: [fig12-r2-change.png](fig12-r2-change.png)
- 캡션: 확인용 87문장 기준 1차와 각 튜닝 조건의 정확도 비교.
- 쓴 데이터: facts.json → by_setting.check
- 대조한 값: Soniox 1차 meaning_rate: 62% / Soniox 튜닝 meaning_rate: 78% / DeepL 튜닝2 names_llm_rate: 78%
- 해석·처리: DeepL 튜닝2는 지원 쌍이 1개 늘어 1차와 전체 분모가 다르다. 동일 쌍 비교는 그림 16을 함께 본다.

## 그림 13

- 파일: [fig13-r2-latency.png](fig13-r2-latency.png)
- 캡션: 설정별 첫 반응·완료 지연 분포와 중앙값.
- 쓴 데이터: r2data.json → rows[].e[].f · c / facts.json 중앙값
- 대조한 값: Soniox 1차 첫 반응 중앙값 4.054초(2,088건) / GPT 1차 완료 중앙값 2.561초(1,939건) / Soniox 튜닝 완료 중앙값 0.647초(2,087건)
- 해석·처리: 전체 문장, 지원·정상 칸 중 지연이 있는 건. 첫 반응 0~12초(0.25초 구간), 완료 -0.5~6초(0.125초 구간). 상한 초과는 마지막 칸, 하한 미만은 첫 칸에 합산했다. 원자료는 바꾸지 않았으며 중앙값은 원자료 기준이다. 같은 열의 가로축·구간은 같고 세로축은 패널별 건수다. Soniox 1차 첫 반응: 하한 미만 0건 · 상한 초과 3건 / Soniox 1차 완료: 하한 미만 0건 · 상한 초과 0건 / Soniox 튜닝 첫 반응: 하한 미만 0건 · 상한 초과 2건 / Soniox 튜닝 완료: 하한 미만 0건 · 상한 초과 0건 / DeepL 1차 첫 반응: 하한 미만 0건 · 상한 초과 0건 / DeepL 1차 완료: 하한 미만 0건 · 상한 초과 1건 / DeepL 튜닝1 첫 반응: 하한 미만 0건 · 상한 초과 1건 / DeepL 튜닝1 완료: 하한 미만 0건 · 상한 초과 0건 / DeepL 튜닝2 첫 반응: 하한 미만 0건 · 상한 초과 79건 / DeepL 튜닝2 완료: 하한 미만 0건 · 상한 초과 65건 / GPT 1차 첫 반응: 하한 미만 0건 · 상한 초과 7건 / GPT 1차 완료: 하한 미만 0건 · 상한 초과 73건

## 그림 14

- 파일: [fig14-r2-deepl-stage.png](fig14-r2-deepl-stage.png)
- 캡션: DeepL 튜닝2의 받아쓰기 확정·번역 응답 지연 분포.
- 쓴 데이터: r2data.json → D3.stg / facts.json → deepl3_stage_*
- 대조한 값: 받아쓰기: 중앙값 1.248초 · 1902건 / 번역: 중앙값 1.345초 · 1902건
- 해석·처리: 받아쓰기는 말 끝부터 확정까지, 번역은 확정부터 응답까지다. 0~6초를 0.125초 구간으로 표시하고 6초 초과는 마지막 칸, 0초 미만은 첫 칸에 합산했다. 중앙값은 원자료 기준이며 받아쓰기는 옅은 초록, 번역은 진한 초록이다. 받아쓰기 확정: 0초 미만 30건 · 6초 초과 0건 / 번역 응답: 0초 미만 0건 · 6초 초과 59건

## 그림 15

- 파일: [fig15-r2-name-changes.png](fig15-r2-name-changes.png)
- 캡션: 각 튜닝 조건에서 나아진 이름·나빠진 이름 상위 10개.
- 쓴 데이터: facts.json → name_changes
- 대조한 값: Soniox 튜닝: 나아짐 1위 슈링크유니버스 23회 · 나빠짐 1위 쥬베룩 2회 / DeepL 튜닝1: 나아짐 1위 슈링크유니버스 19회 · 나빠짐 1위 리도카인 마취 5회 / DeepL 튜닝2: 나아짐 1위 슈링크유니버스 18회 · 나빠짐 1위 리도카인 마취 5회
- 해석·처리: 기계 채점이 맞음으로 바뀐 횟수와 맞음에서 벗어난 횟수. 좌우 이름 목록은 독립 순위이며 전체 문장 중 공통 지원 칸만 비교했다. 영문 약자가 들어간 시술명은 그림에서 한글 독음으로 표시하고 정본 이름은 대조 값에 보존했다.

## 그림 16

- 파일: [fig16-r2-names-pair.png](fig16-r2-names-pair.png)
- 캡션: 언어쌍별 시술명 LLM 채점 정확도의 1차·튜닝 비교.
- 쓴 데이터: facts.json → by_pair
- 대조한 값: 한국어 → 중국어 간체 / Soniox 1차: 49% / 한국어 → 중국어 간체 / Soniox 튜닝: 86% / 한국어 → 중국어 간체 / DeepL 튜닝2: 88%
- 해석·처리: 비교 전후 중 하나라도 미지원이면 빈칸이다. 따라서 DeepL 튜닝2의 한국어→광둥어 신규 지원 값도 이 그림에는 표시하지 않았다.

## 검증

16장 생성·가로 픽셀·300dpi·캔버스 내 텍스트·입력 SHA-256 불변 검사를 통과했다. 히스토그램은 원자료 개수와 중앙값을 facts.json과 수치 대조했다. 한글 글리프 경고 없이 생성되며 실물 이미지 검수 결과는 작업 보고서에 남긴다.

입력 파일 SHA-256:

- `facts.json`: `e2e616febd36a530eaa1b72351e3a8fcdf86142feacdd2e9644e88ab7e19938f`
- `r2data.json`: `27fe37acbf23af903e55e016d0d7829ba812a434d88291b2f73136e220c45864`
- `survey-1-data.json`: `1a56ea7d5b918f5f54c602e22f1cd1ccdb5022b4e9b0c4cf74dee201c1bcb9ed`
- `eval-plan.html`: `70a93d8bc75df231b40448c6c8832da904f85fbaf57ddabeda90bcbef348123e`
