# 발주서 — 보고서 그림 6장 고치기 (Codex)

앞 작업: `orchestration/work/tongky/report-figures-brief.md` · 보고 `report-figures-report.md` · 코드 `para/projects/summer-star/interpret-pwa/eval/report/scripts/figures.py`. 같은 톤 · 같은 파일 이름으로 고친다(덮어씀). python = `eval/scripts/.venv/bin/python`.

## 고칠 것 (코디 검수)
1. **fig03**: 「DeepL 1차」 이름표가 DeepL 튜닝1 네모 아래에 붙어 있음 → 속 빈 초록 점(1.85초 · 73%) 바로 옆으로. 이름표끼리 겹치지 않게.
2. **fig11**: 빗금 칸 위 % 숫자(78% · 65% · 48% · 35%)가 빗금에 묻혀 안 읽힘 → 숫자에 흰 바탕 상자, 또는 막대 오른쪽 밖에 표기.
3. **fig14**: x축이 −5~15초라 분포가 한 칸에 몰림 → 0~6초(넘는 값은 맨 오른쪽 칸에 모으고 축 끝 「6초+」). 두 줄 색 대비 분명히(받아쓰기 옅은 초록 · 번역 진한 초록).
4. **fig08 · fig13**: x축 0~20초+ 라 몸통이 눌림 → 첫 반응 0~12초 · 완료 −0.5~6초, 넘는 값은 맨 끝 칸 + 축 끝 「12초+」 「6초+」.
5. **fig12**: 위 두 칸(Soniox · DeepL 튜닝1)에도 x축 지표 이름 붙이기.
6. **용어 통일(모든 그림)**: 「언어 모델 판정/채점」 → 「LLM 채점」, 「기계 판정」 → 「기계 채점」. fig01 · 02 흐름도의 「언어 모델 채점」도 「LLM 채점」.

## 검사
- 고친 그림을 직접 열어 확인(겹침 · 잘림 · 숫자 읽힘). facts.json 대표 값 대조 유지. figures.md 갱신(캡션 용어 포함). DONE 그대로.

## 하지 말 것
- 데이터 · 다른 파일 수정 금지 · 유료 API 금지 · 커밋 금지.

## 끝나면
`orchestration/work/tongky/report-figures-fix-report.md` 3~6줄 후 worker_done.
