# 발주서 — 통키 실시간 통역 엔진 평가 보고서 (docx)

## 목표
1차(사전 끔) · 2차(튜닝) 평가 결과 보고서를 **docx 하나**로 완성한다. 그림은 Codex 워커가 따로 만들고 있다(`eval/report/figures/`, 다 되면 `DONE` 파일이 생김).

## 위치 (eval/ = `para/projects/summer-star/interpret-pwa/eval/`)
- 결과물: `eval/report/tongky-eval-report.docx`
- 글 초안: `eval/report/draft/report.md` (docx 와 같은 내용 · 검토용)
- 만드는 코드: `eval/report/scripts/build_docx.py` (다시 돌리면 같은 docx). python 은 `eval/scripts/.venv/bin/python`, 필요하면 `python-docx` 설치. docx 스킬이 있으면 참고.

## 숫자 · 사실 원천 (읽기 전용 — 여기 없는 숫자는 쓰지 않는다)
- **`eval/report/facts.json`** — 모든 지표의 정본. 설정 6개(S1 Soniox 1차 · S3 Soniox 튜닝 · D1 DeepL 1차 · D2 DeepL 튜닝1 · D3 DeepL 튜닝2 · G1 GPT 1차) × split(all 174문장 · check 확인하는 쪽 87 · select 고르는 쪽 87).
- 진행 · 결정 기록: `orchestration/work/tongky/eval-plan.html`(평가 계획 3탭 내용) · 아티팩트 5탭 내용(튜닝 설정 — `eval/data/tuning-conditions.json` · `eval/tuning/survey-1.md`) · 보고들: `orchestration/work/tongky/eval-runner-report.md` · `eval-fix-report.md` · `eval-tuning-report.md` · `tuning-survey-report.md` · `soniox-research-report.md` · `deepl-research-report.md` · 엔진 조사 `eval/engine/*.md`.
- 원본 데이터(부록 표): `eval/data/ko-sentences.json`(174문장) · `ko-translations.json`(6개 언어 정답) · `ko-directions.json` · `eval/check/names-by-lang.json`(시술명 240 · 언어별 표기) · `eval/data/tuning-prompt.json` · `tuning-lexicon.json`(단어집 641줄) · `tuning-conditions.json` · `split-1.json` · `eval/results/full-2/run.json`(쌍별 실제 적용값 conditions) · `eval/audio/manifest.json`.

## 문체 (꼭 지킨다)
- **개조식**: 글머리표 줄 · 명사형 종결(「~함」 「~임」 「~됨」 「~없음」 또는 명사로 끝). 문단 서술 최소.
- **의무문 금지**: 「~해야 한다」 「~할 것」 「~하라」 「~필요가 있다」 쓰지 않는다. 다음 일은 「남은 일: ~ 확인」처럼 명사형.
- 원 숫자 기호(①②③) 쓰지 않는다. 설정 이름은 「Soniox 1차 · Soniox 튜닝 · DeepL 1차 · DeepL 튜닝1 · DeepL 튜닝2 · GPT 1차」.
- 숫자는 facts.json 그대로(반올림만). 「확인하는 쪽 87문장」 = 단어집 고를 때 안 본 문장이라 실제 개선 폭에 가까운 값 — 핵심 결론 숫자는 이 값을 쓰고 전체 174 값을 같이 적는다.
- 영어 · 기호 남발 금지. 용어는 처음 나올 때 한 줄로 풀이(뜻 맞음 · 시술명 기계 채점 / LLM 채점 · 첫 반응 · 완료 지연 · 회당 비용 · 확인하는 쪽).
- 읽는 사람: 회사 내부 의사결정자 + 개발팀. 결론은 데이터가 가리키는 대로 쓰되 과장 없이.

## 구성
**표지**: 제목 「통키 실시간 통역 엔진 평가 보고서 — 1차 비교 · 2차 튜닝」 · 날짜 2026-12-10 · 버전.
**목차**.

1. **실험 개요** (1쪽) — 목적 · 대상(엔진 3 · 언어쌍 12 · 문장 174 · 음성 1,218) · 방법 요약 · 그림 01.
2. **실험 결과** (1~2쪽) — 그림 03 · 표 「핵심 지표」(설정 6 × 뜻 맞음 · 시술명 LLM · 시술명 기계 · 수치 · 첫 반응 · 완료 지연 · 회당 비용 — 확인하는 쪽 87, 괄호에 전체 174) · 그림 04 · 핵심 발견 5~7줄.
3. **실험 결론** (1쪽) — 엔진별 평가 한 줄씩 · 추천 설정과 까닭(데이터 기준) · 비용 · 한계 · 남은 일.
4. **평가셋 만들기** — 문장 174(흐름 · 시술명 문장 구성) · 정답 번역 6개 언어 검수 · 확정 · 시술명 240 표기 · 예시 문장 하나(원문 + 정답 6개 표).
5. **음성 만들기** — ElevenLabs · 7개 언어 1,218개 · 화자 · 디렉션(manifest · audio 보고 기준).
6. **엔진 조사** — 엔진별 연결 · 언어 지원 · 사전 · 요금 비교 표(`eval/engine/*.md`).
7. **평가 방법** — 그림 02 · 실시간 스트리밍 · 동시 투입 · 기록지(예시) · 채점 기준 표(기계 · LLM) · 지연 · 비용 정의.
8. **1차 결과 (사전 끔)** — 그림 05 · 06 · 07 · 08 · 09 · 지연 최소~최대 표 · 엔진별 정리.
9. **튜닝 설계** — 엔진별 튜닝 손잡이 표(GPT 제외 까닭) · 그림 10 · 11 · 단어집(시술명 · 부위 · 고민 · 넣는 순서 · 압축) · 프롬프트(운영 원문 + 숫자 지시) · 고르는 쪽/확인하는 쪽 나눔 · 조건 3개 표 · 실행 중 바꾼 것 3가지.
10. **2차 결과 (튜닝)** — 그림 12 · 13 · 14 · 15 · 16 · 언어쌍별 변화 표 · 엔진별 정리 · 부풀림 확인(고르는 쪽 vs 확인하는 쪽).
11. **한계와 남은 일** — 평가 시술명이 모두 단어집에 들어 있음 · DeepL 분당 단가 미정 · 태→한 단어집 자름 · 숫자 지시 효과 없음 · 대만→한 DeepL 하락 · GPT 실제 금액 미입력.

**부록 — 원본을 표로 (보기 좋게: 머리 행 음영 · 얇은 선 · 넓은 표는 가로 방향 구역)**
- A. **실제 사용 문구**: 운영 프롬프트 원문(general 3쌍 · text 4문장) · 2차 추가 숫자 지시 · DeepL 튜닝2 에 넣은 custom_instructions(나눈 그대로) · context — 원문 그대로(영어) + 한국어 뜻 한 줄.
- B. **조건별 · 쌍별 실제 적용값**: run.json conditions — 쌍 × (Soniox context 글자 · 인식/번역 단어집 줄 수 · DeepL 인식 단어집 개수/글자 · 번역 단어집 줄 · 지시 개수).
- C. **번역 · 인식 단어집 전체**(tuning-lexicon.json 641줄): 종류별로 나눠 표 — 칸 = ko · zh · zh-Hant · yue · ja · en · th (넓으니 가로 구역, 필요하면 두 표로 나눔). 2차에 실제로 들어간 줄(used_full2) 표시 칸.
- D. **평가 문장 174 원문**(ID · 종류 · 화자 · 원문 · 디렉션 요약).
- E. **정답 번역** 6개 언어(ID × 언어 — 언어별 표 또는 ID 순 한 표, 가로 구역).
- F. **시술명 240 언어별 정답 · 허용 표기**(names-by-lang).
- G. **언어쌍별 전체 지표**(facts.by_pair — 쌍 × 설정 6 × 뜻 · 시술명 LLM · 시술명 기계 · 수치 · 완료 지연).
- H. **용어 · 파일 위치**(결과 폴더 · 데이터 파일 · 스크립트).

## 그림 넣기
- 그림 번호 · 파일은 `orchestration/work/tongky/report-figures-brief.md` 의 표 그대로(fig01 ~ fig16). 캡션은 `figures/figures.md` 를 쓰되 「그림 N. …」 형식.
- 글을 먼저 쓰고(draft/report.md), `eval/report/figures/DONE` 이 생기면 docx 를 만든다. 기다리는 동안 부록 표 생성 코드를 먼저 짠다. DONE 이 오래 안 생기면(60분) ask 로 묻는다.

## docx 서식
- A4 · 여백 보통 · 본문 한글 글꼴 하나(맑은 고딕 또는 Apple SD Gothic Neo) 10pt · 제목 단계 3개 · 표 머리 음영 · 그림 가로 16cm · 쪽 번호 · 목차 필드.
- 부록 넓은 표는 가로 방향 구역.

## 검사 (끝나기 전에)
- 본문 숫자를 facts.json 과 대조(핵심 표 전부 · 본문 숫자 표본 20개) — 보고에 대조 결과.
- 의무문 · 원 숫자 기호 grep 0(「해야」 「할 것」 「필요가 있」 「①」 「②」 「③」).
- docx 를 PDF 로 바꿔(LibreOffice `soffice --headless --convert-to pdf` 가 있으면) 몇 쪽을 이미지로 보고 그림 · 표 깨짐 없는지 확인. 없으면 그 사실을 보고.

## 하지 말 것
- facts.json · data · results · 그림 파일 수정 금지(그림이 틀렸으면 보고에 적는다). 유료 API 호출 금지. 커밋 · 푸시 금지. 공개 레포 — 개인 정보 · 키 금지.

## 끝나면
`orchestration/work/tongky/report-writer-report.md` 에 보고(쪽 수 · 그림 · 표 개수 · 대조 결과 · 확인 못 한 것) 후 worker_done.
