#!/usr/bin/env python3
"""통키 통역 엔진 평가 보고서 — docx + 글 초안(md) 생성.

실행: eval/scripts/.venv/bin/python eval/report/scripts/build_docx.py [--no-figures]
숫자 정본 = eval/report/facts.json (본문 숫자는 전부 여기서 읽는다). 부록 표 = eval/ 아래 원본 데이터.
같은 내용(blocks)에서 docx 와 draft/report.md 를 같이 만든다. 다시 돌리면 같은 결과.
"""
import json, re, sys, collections
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPORT = HERE.parent                      # eval/report
EVAL = REPORT.parent                      # eval
FIGDIR = REPORT / "figures"
OUT_DOCX = REPORT / "tongky-eval-report.docx"
OUT_MD = REPORT / "draft" / "report.md"
USE_FIG = "--no-figures" not in sys.argv

F = json.load(open(REPORT / "facts.json"))
BS = F["by_setting"]; BP = F["by_pair"]; DIR = F["direction"]
SET = F["settings"]            # S1 ... G1 -> 이름
ORDER = ["S1", "S3", "D1", "D2", "D3", "G1"]
NAME = {k: SET[k] for k in ORDER}
PAIRS = F["pairs"]
LANG = {"ko": "한국어", "zh": "중국어(간체)", "zh-Hant": "중국어(번체)", "yue": "광둥어", "ja": "일본어", "en": "영어", "th": "태국어"}


def plabel(p):
    for l in ["zh-Hant", "yue", "zh", "ja", "en", "th"]:
        if p == "ko-" + l:
            return f"한→{LANG[l].replace('중국어','중')}"
        if p == l + "-ko":
            return f"{LANG[l].replace('중국어','중')}→한"
    return p


def pc(x):
    return "—" if x is None else f"{x*100:.0f}%"


def sec(x, nd=2):
    return "—" if x is None else f"{x:.{nd}f}"


def m(split, s, key):
    return BS[split][s][key]


def both(s, key, fmt=pc):
    """확인하는 쪽 87 값 (괄호: 전체 174)"""
    return f"{fmt(m('check', s, key))} ({fmt(m('all', s, key))})"


def lat(split, s, which):
    return BS[split][s][f"latency_{which}_s"]["median"]


def dpp(a, b):
    return f"{abs(b-a)*100:.0f}%p"


def updown(a, b):
    return ("상승" if b > a else "하락")


# ------------------------------------------------------------------ 그림
FIGS = {
    1: ("fig01-flow-experiment", "실험 전체 흐름"),
    2: ("fig02-flow-measure", "실측 → 측정 흐름"),
    3: ("fig03-accuracy-latency", "설정별 완료 지연과 뜻 맞음"),
    4: ("fig04-heatmap-meaning", "언어쌍 × 설정 뜻 맞음 (%)"),
    5: ("fig05-r1-verdict", "1차 뜻 판정 구성"),
    6: ("fig06-r1-errors", "1차 오류 유형 건수"),
    7: ("fig07-r1-names", "1차 시술명 정확도 — 기계 채점 대 LLM 채점"),
    8: ("fig08-r1-latency", "1차 지연 분포 (첫 반응 · 완료)"),
    9: ("fig09-r1-cost", "1차 회당 비용"),
    10: ("fig10-r1-missed-names", "1차에서 자주 놓친 시술명 상위 20"),
    11: ("fig11-r1-cause", "1차 시술명 실패 원인 — 인식 틀림 대 번역 틀림"),
    12: ("fig12-r2-change", "1차 → 2차 변화 (확인하는 쪽 87문장)"),
    13: ("fig13-r2-latency", "2차 포함 지연 분포"),
    14: ("fig14-r2-deepl-stage", "DeepL 튜닝2 단계별 지연"),
    15: ("fig15-r2-name-changes", "이름별 나아짐 · 나빠짐"),
    16: ("fig16-r2-names-pair", "언어쌍별 시술명(LLM) 1차 → 2차"),
}
CAPT = {}
fm = FIGDIR / "figures.md"
if fm.exists():
    cur = None
    for line in fm.read_text(encoding="utf-8").splitlines():
        mm = re.match(r"##\s*그림\s*(\d+)", line)
        if mm:
            cur = int(mm.group(1)); continue
        mm = re.match(r"-\s*캡션:\s*(.+)", line)
        if mm and cur:
            CAPT[cur] = re.sub(r"^그림\s*\d+\.\s*", "", mm.group(1).strip())


def fig_block(n):
    base, default = FIGS[n]
    cap = CAPT.get(n, default)
    return ("fig", n, f"그림 {n}. {cap}", FIGDIR / f"{base}.png")


# ------------------------------------------------------------------ 원본 데이터
SENT = json.load(open(EVAL / "data/ko-sentences.json"))
TRANS = json.load(open(EVAL / "data/ko-translations.json"))
DIRS = json.load(open(EVAL / "data/ko-directions.json"))["directions"]
NAMES = json.load(open(EVAL / "check/names-by-lang.json"))
LEX = json.load(open(EVAL / "data/tuning-lexicon.json"))
PROMPT = json.load(open(EVAL / "data/tuning-prompt.json"))
COND = json.load(open(EVAL / "data/tuning-conditions.json"))
MAN = json.load(open(EVAL / "audio/manifest.json"))["files"]
RUN2 = json.load(open(EVAL / "results/full-2/run.json"))
SPLIT = json.load(open(EVAL / "data/split-1.json"))
sentences = SENT["sentences"]
tr = {t["sentence_id"]: t for t in TRANS["translations"]}
dr = {d["sentence_id"]: d for d in DIRS}
n_flow = sum(1 for s in sentences if s["set"] == "흐름")
n_name = sum(1 for s in sentences if s["set"] == "시술명")
n_staff = sum(1 for s in sentences if s["side"] == "staff")
n_cust = sum(1 for s in sentences if s["side"] == "customer")
sit = collections.Counter(s["situation"] for s in sentences)
ev = F["eval_set"]
total_min = sum(x.get("duration_sec", 0) for x in MAN) / 60
lang_min = {l: sum(x.get("duration_sec", 0) for x in MAN if x["lang"] == l) / 60 for l in LANG}
lang_voice = {l: len(set(x["voice_id"] for x in MAN if x["lang"] == l)) for l in LANG}
style_cnt = collections.Counter(d["style"] for d in DIRS)
speed_cnt = collections.Counter(d["speed"] for d in DIRS)
voice_cnt = collections.Counter(d["voice"] for d in DIRS)
lex_terms = LEX["terms"]
lex_cnt = collections.Counter(t["type"] for t in lex_terms)
n_proper = sum(1 for t in lex_terms if t.get("proper"))
n_missing_names = len(NAMES["missing"])

B = []   # blocks
def H1(t): B.append(("h1", t))
def H2(t): B.append(("h2", t))
def H3(t): B.append(("h3", t))
def P(t): B.append(("p", t))
def L(t, lv=0): B.append(("b", t, lv))
def T(header, rows, widths=None, size=8.5, cap=None, note=None): B.append(("t", header, rows, widths, size, cap, note))
def FIG(n): B.append(fig_block(n))
def LAND(): B.append(("land",))
def PB(): B.append(("pb",))

# ================================================================== 표지 · 목차
B.append(("cover",))
B.append(("toc",))

# ================================================================== 1. 실험 개요
H1("1. 실험 개요")
H2("1-1. 목적")
L("통키 실시간 통역에 쓸 엔진 선정 근거 마련 — 같은 음성을 같은 방식으로 세 엔진에 넣어 비교")
L("2차: 사전(단어집)·프롬프트 튜닝으로 시술명·뜻이 얼마나 오르는지, 지연·비용이 얼마나 늘어나는지 측정")
H2("1-2. 대상")
T(["항목", "내용"], [
    ["엔진 3", "Soniox · GPT(gpt-realtime-translate) · DeepL Voice"],
    ["언어", "한국어 + 6개 언어(중국어 간체 · 중국어 번체 · 광둥어 · 일본어 · 영어 · 태국어)"],
    ["언어쌍 12", "한국어→6개 언어 6쌍 + 6개 언어→한국어 6쌍"],
    ["평가 문장", f"{ev['sentences']}문장(상담 흐름 {n_flow} + 시술명 중심 {n_name}) · 시술명 {ev['names']}개"],
    ["평가 음성", f"{ev['audio_files']:,}개(174문장 × 7개 언어, ElevenLabs 합성)"],
    ["실행", "1차 6,264칸(사전 끔 · 3엔진) + 2차 6,264칸(튜닝 3조건, 미지원 522칸 포함)"],
], widths=[3.5, 12.5], size=9)
H2("1-3. 방법 요약")
L("음성을 실제 말 속도(0.1초 조각)로 실시간 전송, 끝에 무음 2초 — 문장마다 새 연결, 세 엔진 동시 투입")
L("1차: 세 엔진 모두 사전 끔. GPT 는 사전을 넣을 곳이 없어 1차만 실시")
L("채점: 시술명 · 수치 · 지연 · 비용은 기계, 뜻 · 부정 뒤집힘 · 누락 · 추가는 LLM 판정")
L("2차: Soniox 1조건 · DeepL 2조건 튜닝. 174문장을 둘로 나눠 한쪽(고르는 쪽 87)으로만 단어집을 고르고, 다른 쪽(확인하는 쪽 87)으로 최종 점수 산출")
H2("1-4. 비교 설정 6개")
T(["설정", "엔진", "내용", "칸 수(전체 174문장 기준)"], [
    [NAME["S1"], "Soniox", "사전 끔 (1차)", f"{BS['all']['S1']['cells']:,}"],
    [NAME["S3"], "Soniox", "프롬프트 + 인식 단어집 + 번역 단어집을 context 로 전달", f"{BS['all']['S3']['cells']:,}"],
    [NAME["D1"], "DeepL Voice", "사전 끔 (1차) · 광둥어 미지원", f"{BS['all']['D1']['cells']:,} (미지원 {BS['all']['D1']['unsupported']})"],
    [NAME["D2"], "DeepL Voice", "인식 단어집(spoken terms) + 번역 단어집(glossary)", f"{BS['all']['D2']['cells']:,} (미지원 {BS['all']['D2']['unsupported']})"],
    [NAME["D3"], "DeepL Voice + 텍스트 번역", "Voice 로 받아쓰기(인식 단어집) 후 텍스트 번역에 번역 단어집 + 지시문 + 맥락", f"{BS['all']['D3']['cells']:,} (미지원 {BS['all']['D3']['unsupported']})"],
    [NAME["G1"], "GPT", "사전 끔 (1차)", f"{BS['all']['G1']['cells']:,}"],
], widths=[2.8, 3.2, 7.2, 2.8], size=9)
H2("1-5. 용어")
L("뜻 맞음: LLM 이 정답 번역과 비교해 「맞음 · 부분 · 틀림」 중 「맞음」으로 판정한 칸의 비율")
L("시술명 기계 채점: 정답 표기(또는 허용 표기)가 번역문에 글자 그대로 있는지 확인 — 엄격한 기준")
L("시술명 LLM 채점: 표기가 달라도 같은 시술을 가리키면 맞음으로 인정 — 뜻 기준")
L("첫 반응: 첫 음성 조각 전송 → 첫 번역 결과 수신 (말하는 도중 따라오는 속도)")
L("완료 지연: 말 끝(마지막 음성 조각 전송) → 마지막 확정 번역 수신 (말이 끝나고 기다리는 시간)")
L("회당 비용: 문장 1회(연결 1개) 처리 비용")
L("확인하는 쪽 / 고르는 쪽: 174문장을 87 · 87 로 나눈 것. 단어집을 고를 때 본 문장이 고르는 쪽, 보지 않은 문장이 확인하는 쪽 — 확인하는 쪽 값이 실제 개선 폭에 가까움")
FIG(1)

# ================================================================== 2. 실험 결과
H1("2. 실험 결과")
P("표기: 확인하는 쪽 87문장 값(괄호 = 전체 174문장). DeepL 은 광둥어 2쌍이 미지원이라 10쌍 기준.")
FIG(3)
rows = []
for s in ORDER:
    cost = {"S1": f"${m('all','S1','cost_per_run_usd'):.4f}", "S3": f"${m('all','S3','cost_per_run_usd'):.4f}",
            "G1": f"${m('all','G1','cost_per_run_usd'):.4f} (예상)"}.get(s, "단가 미정")
    rows.append([NAME[s], both(s, "meaning_rate"), both(s, "names_llm_rate"), both(s, "names_machine_rate"),
                 both(s, "numbers_rate"),
                 f"{sec(lat('check',s,'first'),1)} ({sec(lat('all',s,'first'),1)})",
                 f"{sec(lat('check',s,'final'))} ({sec(lat('all',s,'final'))})", cost])
T(["설정", "뜻 맞음", "시술명 LLM", "시술명 기계", "수치", "첫 반응(초 · 중앙)", "완료 지연(초 · 중앙)", "회당 비용"], rows,
  widths=[2.4, 2.1, 2.1, 2.1, 1.9, 2.1, 2.1, 1.9], size=8,
  cap="표 1. 핵심 지표 (확인하는 쪽 87문장 · 괄호 = 전체 174문장)",
  note="회당 비용: Soniox = 실제 사용 금액 ÷ 실행 횟수 · GPT = 길이 × 단가 예상(실제 금액 미입력) · DeepL = 분당 단가 미정.")
FIG(4)
H2("핵심 발견")
s1, s3, d1, d2, d3, g1 = [m("check", s, "meaning_rate") for s in ORDER]
n1, n3, nd1, nd2, nd3, ng = [m("check", s, "names_llm_rate") for s in ORDER]
c1, c3 = m("check", "S1", "names_machine_rate"), m("check", "S3", "names_machine_rate")
# 같은 10쌍(광둥어 2쌍 제외) 평균
ten = [p for p in PAIRS if "yue" not in p]
def avg(s, key):
    return sum(BP[p][s][key] for p in ten) / len(ten)
a1, a3, ag = avg("S1", "meaning_rate"), avg("S3", "meaning_rate"), avg("G1", "meaning_rate")
L(f"**튜닝 효과는 시술명에서 가장 큼.** Soniox 시술명(LLM) {pc(n1)} → {pc(n3)}({dpp(n1,n3)} 상승), 기계 채점 {pc(c1)} → {pc(c3)}. 뜻 맞음 {pc(s1)} → {pc(s3)}({dpp(s1,s3)} 상승)")
L(f"DeepL 은 튜닝 효과가 작음. 뜻 맞음 {pc(d1)} → 튜닝1 {pc(d2)} · 튜닝2 {pc(d3)}(각 {dpp(d1,d2)} · {dpp(d1,d3)} 상승), 시술명(LLM) {pc(nd1)} → {pc(nd2)} · {pc(nd3)}")
L(f"1차(사전 끔)에서는 DeepL {pc(d1)} > Soniox {pc(s1)} > GPT {pc(g1)}. 단 DeepL 은 광둥어 2쌍을 뺀 10쌍 값이라, 같은 10쌍으로 맞추면 Soniox 1차 {pc(a1)} · GPT {pc(ag)}(전체 174문장 평균). 튜닝 후 Soniox(10쌍 {pc(a3)})가 DeepL 튜닝2({pc(m('all','D3','meaning_rate'))} · 전체 174문장)와 같은 수준")
L(f"지연: 완료 지연은 Soniox {sec(lat('check','S1','final'))}초(1차) · {sec(lat('check','S3','final'))}초(튜닝)로 가장 짧고 튜닝 전후 차이 없음. DeepL {sec(lat('check','D1','final'))}초(1차) → 튜닝2 {sec(lat('check','D3','final'))}초. GPT 는 첫 반응 {sec(lat('check','G1','first'),1)}초로 가장 빠르나 완료까지 {sec(lat('check','G1','final'))}초")
L(f"비용: Soniox 튜닝 회당 ${m('all','S3','cost_per_run_usd'):.4f}로 1차(${m('all','S1','cost_per_run_usd'):.4f})의 약 {m('all','S3','cost_per_run_usd')/m('all','S1','cost_per_run_usd'):.0f}배 — context(단어집) 입력 토큰이 회마다 과금됨. DeepL 은 분당 단가 미정")
L(f"수치(숫자 · 단위)는 튜닝으로 오르지 않음: Soniox {pc(m('check','S1','numbers_rate'))} → {pc(m('check','S3','numbers_rate'))}. 숫자 지시문 1줄 효과 없음. GPT {pc(m('check','G1','numbers_rate'))}로 가장 낮음")
zk1, zk2, zk3 = BP["zh-Hant-ko"]["D1"]["meaning_rate"], BP["zh-Hant-ko"]["D2"]["meaning_rate"], BP["zh-Hant-ko"]["D3"]["meaning_rate"]
L(f"언어쌍별 편차 큼: 대만(번체)→한국어는 DeepL 튜닝 후 오히려 하락({pc(zk1)} → {pc(zk2)} · {pc(zk3)}, 전체 174문장). 쌍별 값은 그림 4 · 부록 G")

# ================================================================== 3. 실험 결론
H1("3. 실험 결론")
H2("3-1. 엔진별 평가")
L(f"**Soniox**: 튜닝 시 뜻 {pc(s3)} · 시술명(LLM) {pc(n3)}로 시술명 최고, 완료 지연 {sec(lat('check','S3','final'))}초로 최속, 12쌍 전부 지원. 단점 = 회당 비용 상승(${m('all','S3','cost_per_run_usd'):.4f})")
L(f"**DeepL**: 1차부터 뜻 {pc(d1)}로 안정적이나 튜닝 폭이 작음(뜻 {dpp(d1,d3)} 상승). 지연 큼(튜닝2 완료 {sec(lat('check','D3','final'))}초), 광둥어 미지원, 분당 단가 미정")
L(f"**GPT**: 첫 반응 가장 빠르나({sec(lat('check','G1','first'),1)}초) 뜻 {pc(g1)} · 시술명(LLM) {pc(ng)} · 수치 {pc(m('check','G1','numbers_rate'))}로 전 지표 최하. 사전을 넣을 곳이 없어 튜닝 불가")
H2("3-2. 추천 설정과 까닭 (데이터 기준)")
L(f"추천: **Soniox 튜닝** — 12쌍 전부 지원 + 뜻 {pc(s3)} · 시술명(LLM) {pc(n3)}(확인하는 쪽) + 완료 지연 {sec(lat('check','S3','final'))}초")
L(f"까닭 1: 확인하는 쪽에서 시술명(LLM) {pc(n3)}로 DeepL 튜닝2({pc(nd3)})보다 높고, 뜻은 {pc(s3)}로 DeepL 튜닝2({pc(d3)})와 비슷하거나 높음")
L(f"까닭 2: 완료 지연이 DeepL 튜닝2의 약 {lat('check','D3','final')/lat('check','S3','final'):.0f}분의 1 수준({sec(lat('check','S3','final'))}초 대 {sec(lat('check','D3','final'))}초)")
L("까닭 3: 광둥어 두 방향을 지원하는 쪽은 Soniox · GPT 뿐(DeepL 튜닝2 는 한→광둥어만)")
L("DeepL 튜닝2 는 보조 후보: 뜻은 비슷하나 지연 · 광둥어 · 단가 미정이 걸림")
H2("3-3. 비용")
L(f"Soniox 튜닝 회당 ${m('all','S3','cost_per_run_usd'):.4f}(중앙) — context 입력 토큰이 대부분. 2차 전체 실제 지출 ${F['cost_totals']['soniox_actual_usd']['full-2']:.2f}(1차 ${F['cost_totals']['soniox_actual_usd']['full-1']:.2f})")
L(f"GPT 회당 예상 ${m('all','G1','cost_per_run_usd'):.4f}(길이 × 단가). 실제 청구 금액은 미입력")
L(f"DeepL 사용 분: 1차 {F['cost_totals']['deepl_minutes']['full-1']}분 · 2차 {F['cost_totals']['deepl_minutes']['full-2']}분. 분당 단가 미정이라 회당 비용 산출 불가")
H2("3-4. 한계")
L("평가 시술명이 모두 단어집에 들어 있음 — 단어집에 없는 새 시술명에 대한 성능은 이 평가로 알 수 없음")
L("확인하는 쪽 87문장에도 같은 시술명이 다수 등장(두 문장 이상 나오는 이름 29개는 양쪽에 배치) — 완전히 새로운 이름은 아님")
L("DeepL 은 광둥어 미지원이라 설정 간 평균 비교에 쌍 구성 차이가 섞임")
L("음성은 합성 음성(ElevenLabs) — 실제 현장 소음 · 억양 미반영")
H2("3-5. 남은 일")
L("남은 일: DeepL 분당 단가 확인 → 회당 비용 산출")
L("남은 일: GPT 실제 청구 금액 입력")
L("남은 일: 단어집에 없는 새 시술명 표본으로 일반화 확인")
L("남은 일: 태국어→한국어 단어집 잘림(상세 11장) 해소 후 재측정")
L("남은 일: 대만(번체)→한국어 DeepL 하락 원인 확인")

# ================================================================== 4. 평가셋
H1("4. 평가셋 만들기")
H2("4-1. 문장 174")
L(f"구성: 흐름 문장 {n_flow} + 시술명 문장 {n_name} = {len(sentences)}문장")
L("흐름 문장: 접수 → 상담 → 시술 → 결제까지 대화 흐름. 명동점 상담 · 오더 메모 2,674방문의 갈래 빈도에서 말 꼴만 가져와 새로 작성(원문 복사 0 · 가격 0)")
L(f"시술명 문장: 통키 사전 고유명사 74개 + 명동점 상품표(2026-11-19 · 시술 · 장비 · 약품) 이름을 모두 한 번 이상 포함 — 시술명 {ev['names']}개")
L(f"화자: 직원 {n_staff}문장 · 고객 {n_cust}문장")
L("상황: " + " · ".join(f"{k} {v}" for k, v in sit.most_common()))
L(f"시술명 포함 문장 {sum(1 for s in sentences if s['names'])}개 · 없음 {sum(1 for s in sentences if not s['names'])}개")
H2("4-2. 정답 번역 6개 언어")
L("1차 초안: Claude 작성(사전 고유명사는 통키 시드 2026-11-16.11 의 언어별 표기 사용)")
L("검수: 확인 불가 항목(check/decisions.json) + 리뷰 수정 권장 · 오역 권장안 반영")
L("확정: 2026-12-09 사용자 확정(ko-translations.json, 6개 언어 × 174문장)")
L("사전 표기가 일반어여서 시술을 가리키지 못하는 자리는 별도 기록(dictionary_issues) — 예: 번체 「雷射」(클라리티2 · 엑셀V), 한 이름으로 겹치는 리쥬란 3종")
H2("4-3. 시술명 240 표기")
L(f"시술명 {ev['names']}개 × 6개 언어의 정답 표기 · 허용 표기: names-by-lang.json {len(NAMES['names']):,}행")
L(f"표기를 세우지 못한 자리 {n_missing_names}곳(예: 한 덩어리로 옮겨 이름만의 표기가 없는 경우) — 해당 자리는 기계 채점에서 「기준 없음」으로 제외")
L("부록 F 에 전체 표 수록")
H2("4-4. 예시 문장")
ex = next(s for s in sentences if s["id"] == "F-012")
T(["항목", "내용"], [["문장 ID", ex["id"]], ["원문(한국어)", ex["text"]]] +
  [[LANG[l], tr[ex["id"]][l]] for l in ["zh", "zh-Hant", "yue", "ja", "en", "th"]],
  widths=[3.0, 13.0], size=9, cap="표 2. 평가 문장 예시 (F-012)")

# ================================================================== 5. 음성
H1("5. 음성 만들기")
L(f"도구: ElevenLabs(모델 eleven_v4) — 174문장 × 7개 언어 = {ev['audio_files']:,}개 mp3(44.1 kHz · 128 kbps)")
L(f"총 길이 약 {total_min:.0f}분. 언어별 " + " · ".join(f"{LANG[l]} {lang_min[l]:.1f}분" for l in LANG))
L("같은 문장은 모든 언어에서 같은 성별 · 나이대가 말하도록 고정(디렉션의 화자 × 성별 · 나이대마다 언어별 목소리 1개)")
L("목소리 수: " + " · ".join(f"{LANG[l]} {lang_voice[l]}" for l in LANG) + "(제공자 정보로 나이대를 정확히 못 맞춘 곳은 근사 배정)")
L("디렉션: 문장마다 목소리(성별 · 나이대) · 말투 · 속도를 지정 — 읽는 법이 다른 곳은 읽을 문장을 따로 둠(예: 「50유닛」 → 「오십 유닛」)")
L("목소리 구성: " + " · ".join(f"{k} {v}" for k, v in sorted(voice_cnt.items())))
L("속도: " + " · ".join(f"{k} {v}" for k, v in speed_cnt.items()) + " / 말투 상위: " + " · ".join(f"{k} {v}" for k, v in style_cnt.most_common(6)))
L(f"읽는 법 지정 문장 {sum(1 for d in DIRS if d['reading'])}개 · 메모 {sum(1 for d in DIRS if d['note'])}개")
L("생성 기록(audio/manifest.json): 파일마다 요청 해시 · 글자 수 · 길이 · seed 보존")

# ================================================================== 6. 엔진 조사
H1("6. 엔진 조사")
P("출처: 각 엔진 공식 문서(조사일 2026-12-09 · 12-10 재확인). 문서에 없는 것은 「문서에 없음」으로 표기.")
T(["항목", "Soniox", "GPT (gpt-realtime-translate)", "DeepL Voice"], [
    ["출력", "텍스트", "번역 음성 + 텍스트", "텍스트(+ 선택 음성)"],
    ["연결", "WebSocket · Bearer 키", "WebSocket(실시간 번역)", "REST 로 세션 발급 후 WebSocket"],
    ["오디오 입력", "mp3 그대로", "24 kHz PCM16 변환 필요", "mp3 그대로"],
    ["한 · 중(간체) · 일 · 영 · 태", "지원", "지원 목록 문서에 없음(실측)", "지원(태국어는 원문 언어 지정 필수)"],
    ["중국어 번체 출력", "문서에 없음(운영은 간체 → 번체 변환)", "문서에 없음(실측)", "지원(zh-HANT)"],
    ["광둥어", "문서에 없음(운영은 중국어로 처리)", "문서에 없음(실측)", "미지원"],
    ["사전(인식 · 번역)", "지원(context · 8,000 토큰 한도)", "넣을 곳 없음", "지원(spoken terms · glossary, 태국어 제외)"],
    ["지시문(프롬프트)", "context 의 일반 정보 · 텍스트", "없음", "Voice 에는 없음 · 텍스트 번역 API 에 있음"],
    ["확정 신호", "is_final · <fin>", "없음(session.closed 를 끝으로 봄)", "concluded · end_of_stream"],
    ["단가", "$0.12/시간 + 토큰(context 입력 $4/백만 토큰)", "$0.034/분", "분당 단가 문서에 없음"],
    ["회당(7초) 추정", "사전 끔 약 $0.0002 · 켬 약 $0.02~0.03", "약 $0.004", "합계 올림이면 약 $0.004 · 세션마다 1분 올림이면 약 $0.03"],
    ["동시 연결", "10", "분당 오디오 200분(Build 등급)", "문서에 없음"],
], widths=[3.0, 4.4, 4.2, 4.4], size=8, cap="표 3. 엔진 조사 요약")
L("GPT: 사전 넣을 곳이 없어 사전 켬 조건은 불가 → 1차 비교만 포함")
L("DeepL: 광둥어 두 방향은 호출 없이 「미지원」 칸으로 처리(튜닝2 의 한→광둥어는 텍스트 번역 단계가 광둥어 출력을 지원해 실시)")
L("Soniox: context 는 세션마다 입력 토큰으로 과금됨(실물 확인) — 사전 켬 비용의 대부분")
L("상세: engine/*.md (soniox · deepl · openai · 튜닝 손잡이 문서)")

# ================================================================== 7. 평가 방법
H1("7. 평가 방법")
FIG(2)
H2("7-1. 실시간 스트리밍 · 동시 투입")
L("음성을 실제 말 속도로 0.1초 조각씩 전송, 말 끝에 무음 2초 추가, 문장마다 새 연결")
L("한 쌍(예: 한→중)의 같은 문장을 세 엔진에 동시에 넣어 같은 시간대 · 같은 네트워크 조건에서 비교")
L("원문 · 대상 언어 모두 지정(자동 감지 오류가 번역 점수에 섞이지 않게). GPT 는 원문 지정 칸이 없어 자동 감지, 잘못 알아들은 경우는 채점 때 표시")
L("GPT: 자막이 늦게 오는 현상(pilot 에서 확인)이 있어 말 끝 무음 뒤 출력이 멈출 때까지 무음을 더 보내고 닫음")
L("엔진 이벤트 원본(raw) · 기록지(sheet) · 사용량(usage) · 점수(scores) · 요약(summary)을 실행 폴더에 보존")
H2("7-2. 기록지 (예시)")
P("문장 1줄에 원문 · 정답 · 엔진별 번역문 · 시각 · 길이 · 비용을 기록. 예(ko→zh P-032):")
T(["칸", "내용"], [
    ["원문", "저희 울쎄라는 최신 모델인 울쎄라피 프라임이에요. 깊은 근막층까지 잡아 줘요."],
    ["정답", "我们的超声刀是最新型号Ultherapy PRIME，可以作用到深层筋膜层。"],
    ["평가(예)", "시술명 맞음 1/1 · 수치 해당 없음 · 뜻 맞음 · 부정 · 누락 · 추가 없음 · 지연 ○ms · 비용 $○"],
    ["사유(예)", "[기계] 정답 표기 Ultherapy PRIME 있음 · [LLM] 정답과 같은 뜻"],
], widths=[3.0, 13.0], size=9, cap="표 4. 기록지 예시 (형식 설명용)")
H2("7-3. 채점 기준")
T(["지표", "채점", "기준"], [
    ["시술명(기계)", "스크립트", "정답 표기 · 허용 표기가 번역문에 있으면 맞음. 원문 자리 단위로 계산(긴 이름이 짧은 이름을 덮으면 짧은 쪽은 제외). 정답 표기가 없는 자리는 「기준 없음」으로 제외"],
    ["시술명(LLM)", "LLM", "표기가 달라도 같은 시술을 가리키면 맞음 — 뜻 기준"],
    ["수치", "스크립트", "숫자 · 단위 · 기간 · 횟수를 정규화(한자 · 한국어 고유어 · 태국 숫자 · 영어 낱말, 단위 표)해 정답과 대조"],
    ["뜻", "LLM", "정답과 같은 뜻 = 맞음 · 부정 뒤집힘 · 누락 · 추가로 일부 달라짐 = 부분 · 핵심 뜻 다름 = 틀림. 시술명 표기 · 말투 · 어순 차이는 판정하지 않음"],
    ["부정 · 누락 · 추가", "LLM", "있음 / 없음 + 해당 부분 인용"],
    ["지연", "스크립트", "첫 반응 · 완료 지연(7-4). 엔진 · 방향 · 언어별 중앙값 · p90"],
    ["비용", "계정 사용량", "Soniox = 사용 로그 금액 · DeepL = 사용 분(단가 미정) · GPT = 길이 × 단가 예상"],
], widths=[2.8, 2.2, 11.0], size=8.5, cap="표 5. 채점 기준")
L("판정 사유는 항목마다 [기계] · [LLM] · [사람] 표시. 사람 확인은 판정을 바꿀 때만 기록. LLM 판정은 Claude Code 워커가 수행(판정 비용은 엔진 비용에 미포함)")
H2("7-4. 지연 · 비용 정의")
L("첫 반응 = 첫 번역 결과 수신 시각 − 첫 음성 조각 전송 시각")
L("완료 지연 = 마지막 확정 번역 수신 시각 − 마지막 음성 조각 전송 시각(말 끝). 말 끝보다 먼저 확정되면 0 이하 값이 나올 수 있음")
L("DeepL 튜닝2 는 단계별(받아쓰기 확정 · 번역 응답) 시각을 따로 기록")
L("회당 비용 = 실제 사용 금액 ÷ 실행 횟수(Soniox) · 길이 × 단가(GPT 예상) · DeepL 은 분당 단가 미정")

# ================================================================== 8. 1차 결과
H1("8. 1차 결과 (사전 끔)")
P("기준: 전체 174문장. DeepL 은 광둥어 미지원 2쌍 제외.")
FIG(5)
rows = []
for s in ["S1", "D1", "G1"]:
    a = BS["all"][s]; mc = a["meaning"]
    rows.append([NAME[s], f"{a['judged']:,}", f"{mc.get('맞음',0):,} ({pc(a['meaning_rate'])})", f"{mc.get('부분',0):,}", f"{mc.get('틀림',0):,}",
                 f"{a['negation']}", f"{a['omission']:,}", f"{a['addition']:,}"])
T(["설정", "판정 칸", "맞음", "부분", "틀림", "부정 뒤집힘", "누락", "추가"], rows,
  widths=[2.6, 1.8, 3.0, 1.8, 1.8, 2.0, 1.5, 1.5], size=8.5, cap="표 6. 1차 뜻 판정과 오류 유형 (건수 · 전체 174문장)")
FIG(6)
rows = []
for s in ["S1", "D1", "G1"]:
    a = BS["all"][s]
    rows.append([NAME[s], f"{a['names_machine'][0]:,} / {a['names_machine'][1]:,} ({pc(a['names_machine_rate'])})",
                 f"{a['names_llm'][0]:,} / {a['names_llm'][1]:,} ({pc(a['names_llm_rate'])})",
                 f"{a['numbers'][0]:,} / {a['numbers'][1]:,} ({pc(a['numbers_rate'])})"])
T(["설정", "시술명 기계 채점", "시술명 LLM 채점", "수치"], rows, widths=[3.0, 4.4, 4.4, 4.2], size=8.5,
  cap="표 7. 1차 시술명 · 수치 정확도 (맞은 자리 / 채점 자리 · 전체 174문장)")
FIG(7)
FIG(8)
rows = []
for s in ["S1", "D1", "G1"]:
    f_, l_ = BS["all"][s]["latency_first_s"], BS["all"][s]["latency_final_s"]
    rows.append([NAME[s], "첫 반응", sec(f_["min"]), sec(f_["median"]), sec(f_["p90"]), sec(f_["max"])])
    rows.append(["", "완료 지연", sec(l_["min"]), sec(l_["median"]), sec(l_["p90"]), sec(l_["max"])])
T(["설정", "구분", "최소(초)", "중앙", "p90", "최대"], rows, widths=[3.0, 2.6, 2.4, 2.4, 2.4, 2.4], size=8.5,
  cap="표 8. 1차 지연 최소 ~ 최대 (전체 174문장)")
FIG(9)
H2("엔진별 정리")
a = lambda s, k: m("all", s, k)
L(f"**Soniox**: 뜻 {pc(a('S1','meaning_rate'))} · 시술명(LLM) {pc(a('S1','names_llm_rate'))} · 기계 {pc(a('S1','names_machine_rate'))}. 완료 지연 중앙 {sec(lat('all','S1','final'))}초로 최속, 첫 반응 {sec(lat('all','S1','first'),1)}초. 회당 ${a('S1','cost_per_run_usd'):.4f}")
L(f"**DeepL**: 뜻 {pc(a('D1','meaning_rate'))}로 1차 최고(광둥어 제외 10쌍). 시술명 기계 {pc(a('D1','names_machine_rate'))}로 낮고 LLM {pc(a('D1','names_llm_rate'))}. 완료 지연 {sec(lat('all','D1','final'))}초, 첫 반응 {sec(lat('all','D1','first'),1)}초")
L(f"**GPT**: 뜻 {pc(a('G1','meaning_rate'))} · 시술명(LLM) {pc(a('G1','names_llm_rate'))} · 수치 {pc(a('G1','numbers_rate'))}로 전 지표 최하. 틀림 {a('G1','meaning')['틀림']}칸으로 타 엔진 대비 많음. 첫 반응 {sec(lat('all','G1','first'),1)}초 최속, 완료 {sec(lat('all','G1','final'))}초")
L(f"시술명 기계 채점은 세 엔진 모두 {pc(min(a(s,'names_machine_rate') for s in ['S1','D1','G1']))}~{pc(max(a(s,'names_machine_rate') for s in ['S1','D1','G1']))}로 낮음 — 사전 없이는 시술명 표기가 정답과 다르게 나옴")
L(f"방향별: 한→외국어 뜻 맞음 Soniox {pc(DIR['ko→X']['S1']['meaning_rate'])} · DeepL {pc(DIR['ko→X']['D1']['meaning_rate'])} · GPT {pc(DIR['ko→X']['G1']['meaning_rate'])} / 외국어→한 Soniox {pc(DIR['X→ko']['S1']['meaning_rate'])} · DeepL {pc(DIR['X→ko']['D1']['meaning_rate'])} · GPT {pc(DIR['X→ko']['G1']['meaning_rate'])}")

# ================================================================== 9. 튜닝 설계
H1("9. 튜닝 설계")
H2("9-1. 엔진별 튜닝 손잡이")
T(["엔진", "손잡이", "역할", "이번 평가"], [
    ["Soniox", "context.general", "대화 주제 · 상황(키-값 쌍)", "운영 3쌍 그대로"],
    ["Soniox", "context.text", "배경 설명 글", "운영 4문장 + 숫자 지시 1문장"],
    ["Soniox", "context.terms", "인식 단어집(철자 · 이름)", "사용 — 원문 언어 표기"],
    ["Soniox", "context.translation_terms", "번역 단어집(원문 → 대상 표기)", "사용 — 그 방향만"],
    ["DeepL Voice", "spoken terms", "인식 단어집(언어당 300자)", "사용 — 튜닝1 · 튜닝2"],
    ["DeepL Voice", "glossary", "번역 단어집(태국어 · 광둥어 불가)", "사용 — 튜닝1 · 튜닝2"],
    ["DeepL Voice", "formality", "말투 높낮이", "미사용"],
    ["DeepL 텍스트 번역", "custom_instructions", "지시문(최대 10개 × 300자)", "튜닝2 — 5개(태국어 · 광둥어 대상 제외)"],
    ["DeepL 텍스트 번역", "context · model_type", "맥락 글 · 품질 우선 모델", "튜닝2 — 맥락 3줄 + 품질 우선"],
    ["GPT", "(없음)", "사전 · 지시문을 넣을 곳 없음", "튜닝 제외"],
], widths=[2.8, 3.6, 5.2, 4.4], size=8.5, cap="표 9. 엔진별 튜닝 손잡이")
L("GPT 제외 까닭: 번역 세션에서 바꿀 수 있는 것이 출력 언어 · 입력 전사 · 잡음 제거뿐이고 사전 · 지시문을 넣을 곳이 없음")
L("DeepL 에 지시문을 넣으려면 Voice 단독으로는 불가 — 「Voice 받아쓰기 → 텍스트 번역」 두 단계로만 가능(튜닝2)")
FIG(10)
FIG(11)
L(f"1차 실패 원인은 방향에 따라 갈림: 한→외국어는 번역 틀림 비중이 큼(한국어 인식은 대체로 맞고 현지 표기로 못 옮김) → 번역 단어집 몫. 외국어→한은 인식 틀림이 절반 넘는 쌍이 많음 → 인식 단어집에 현지어 표기 필요")
_gl = [(c.get("deepl-2") or c.get("deepl-3") or {}).get("glossary") for c in RUN2["conditions"].values()]
_gl = [g["entries"] for g in _gl if g]
gmin, gmax = min(_gl), max(_gl)
H2("9-2. 단어집")
L(f"{len(lex_terms)}줄 = 시술명 {lex_cnt['시술명']} · 고민 {lex_cnt['고민']} · 부위 {lex_cnt['부위']} · 상담어 {lex_cnt['상담어']}(고유명사 표시 {n_proper}줄). 줄마다 7개 언어 표기 + 별칭")
L("출처: 시술명 240개 정답 표기(names-by-lang) · 통키 시드 사전 170항목 · 상담 부위 표준 49 · Procedure Hub 고민 · 고르는 쪽 문장에서 나온 상담어 10줄")
L("언어별 표기 중 사람이 직접 만들지 않은 칸(워커 작성 1,666칸)은 전부 검토 완료 처리(사용자 승인 2026-12-10)")
L("넣는 순서: 1순위 = 고르는 쪽 87문장에서 1차에 놓친 말(횟수 순) → 2순위 = 고유명사 → 3순위 = 나머지 시술명. 한도에 닿으면 뒤쪽부터 빠짐")
L("압축: Soniox context 는 한 방향만 담는 등 압축 규칙을 적용해 운영식 대비 약 56% 감소(주로 한 방향만 담기 −45%). 자기 자신으로 매핑하는 줄은 1순위만 유지, 번역 칸 별칭은 제외")
L(f"DeepL 인식 단어집(spoken terms)은 언어당 300자 제한 — 한국어 원문은 127~191위, 외국어 원문은 16~39위에서 가득 참. 번역 단어집은 쌍마다 {gmin}~{gmax}줄(부록 B), 태국어 · 광둥어 불가")
H2("9-3. 프롬프트")
L("운영 통키 프롬프트를 글자 그대로 사용: 일반 정보 3쌍 + 설명 글 4문장(영어 원문, 부록 A)")
L("2차 추가: 숫자 지시 1문장 — 「Keep numbers, units, counts, and durations exactly as spoken, without changing or omitting them.」")
L("Soniox: general · text 로 전달 / DeepL 튜닝2: text 4문장 + 숫자 지시를 문장 하나씩 5개 지시문으로, general 3쌍은 맥락(context)으로 전달")
H2("9-4. 고르는 쪽 / 확인하는 쪽 나눔")
sp = SPLIT["stats"]
L(f"174문장을 87 · 87 로 나눔(seed {SPLIT['seed']}). 층(흐름/시술명 × 직원/고객) 안에서 반반 · 무작위 20,000회 + 맞바꿈 개선")
L(f"맞춘 것: 시술명 자리 {sp['select']['name_slots']} · {sp['check']['name_slots']} · 1차 시술명 실패 수 {sp['select']['full1_name_fails_soniox_deepl']:,} · {sp['check']['full1_name_fails_soniox_deepl']:,} · 숫자 · 부정 문장 수 같게")
L(f"두 문장 이상 나오는 이름 {sp['multi_sentence_names']}개는 모두 양쪽에 배치 — 고르는 쪽에서 본 이름이 확인하는 쪽에도 나옴")
L("고르는 쪽으로만 단어집 순서 · 길이를 정하고, 확인하는 쪽은 마지막에 한 번만 측정 → 단어집에 맞춰 점수가 부풀려지는 것을 점검")
H2("9-5. 조건 3개")
T(["조건(설정 이름)", "엔진 경로", "넣은 것"], [
    [NAME["S3"] + " (soniox-3)", "Soniox 실시간 번역", "context: 일반 정보 3 · 설명 글(4+1문장) · 인식 단어집 · 번역 단어집"],
    [NAME["D2"] + " (deepl-2)", "DeepL Voice 한 번에(받아쓰기 + 번역)", "인식 단어집(300자) · 번역 단어집(태국어 · 광둥어 제외)"],
    [NAME["D3"] + " (deepl-3)", "DeepL Voice 받아쓰기 → 텍스트 번역(품질 우선)", "인식 단어집(300자) · 번역 단어집 · 지시문 5개 · 맥락 3줄"],
], widths=[3.8, 5.0, 7.2], size=8.5, cap="표 10. 2차 조건")
H2("9-6. 실행 중 바꾼 것 3가지")
L("DeepL 튜닝2 번역 단위를 「확정 조각마다」에서 「문장마다」로 변경 — Voice 확정 조각이 낱말 단위로 와서 조각마다 번역하면 뜻이 깨짐(실물 확인). 문장부호에서 모아 번역")
L("DeepL 튜닝2 의 태국어 · 광둥어 대상은 지시문 없이 실행 — 태국어는 문서 언어표에 지원으로 적혀 있으나 실제 호출이 400 으로 거절")
L("Soniox 튜닝의 태국어→한국어 context 를 19,000자로 자름 — 전체 20,174자(8,177 토큰)가 한도 8,000 토큰 초과로 거절됨. 3순위(나머지 시술명) 뒤쪽부터 빠짐")

# ================================================================== 10. 2차 결과
H1("10. 2차 결과 (튜닝)")
P("기준: 확인하는 쪽 87문장(괄호 = 전체 174문장). 비교 기준은 같은 엔진의 1차.")
FIG(12)
rows = []
for s, base in [("S3", "S1"), ("D2", "D1"), ("D3", "D1")]:
    for lab, key in [("뜻 맞음", "meaning_rate"), ("시술명 LLM", "names_llm_rate"), ("시술명 기계", "names_machine_rate"), ("수치", "numbers_rate")]:
        b, t = m("check", base, key), m("check", s, key)
        ba, ta = m("all", base, key), m("all", s, key)
        rows.append([NAME[s], lab, pc(b), pc(t), ("+" if t >= b else "−") + f"{abs(t-b)*100:.0f}%p", f"{pc(ba)} → {pc(ta)}"])
T(["튜닝 설정", "지표", "1차(확인 87)", "2차(확인 87)", "변화", "전체 174 (1차 → 2차)"], rows,
  widths=[2.8, 2.4, 2.6, 2.6, 2.0, 3.6], size=8.5, cap="표 11. 1차 → 2차 변화")
FIG(13)
FIG(14)
dd = BS["all"]["D3"]
L(f"DeepL 튜닝2 단계별(전체 174 중앙): 받아쓰기 확정 {sec(dd['deepl3_stage_recognize_s']['median'])}초 + 번역 응답 {sec(dd['deepl3_stage_translate_s']['median'])}초 = 완료 {sec(dd['latency_final_s']['median'])}초")
FIG(15)
nc = F["name_changes"]
L(f"이름 자리 변화(전체 174): Soniox 튜닝 나아짐 {nc['S3']['improved_slots']:,} · 나빠짐 {nc['S3']['regressed_slots']} / DeepL 튜닝1 {nc['D2']['improved_slots']} · {nc['D2']['regressed_slots']} / 튜닝2 {nc['D3']['improved_slots']} · {nc['D3']['regressed_slots']} (나아진 자리 : 나빠진 자리)")
L("Soniox 나아진 이름 상위: " + " · ".join(f"{n}({c})" for n, c in nc["S3"]["top_improved"][:6]))
FIG(16)
H2("언어쌍별 변화 (전체 174문장)")
rows = []
for p in PAIRS:
    r = BP[p]
    def seq(*ss, key="meaning_rate"):
        return " → ".join(pc(r[s][key]) if r[s].get(key) is not None else "미지원" for s in ss)
    rows.append([plabel(p), seq("S1", "S3"), seq("D1", "D2", "D3"), seq("S1", "S3", key="names_llm_rate"), seq("D1", "D2", "D3", key="names_llm_rate")])
T(["언어쌍", "Soniox 뜻(1차 → 튜닝)", "DeepL 뜻(1차 → 튜닝1 → 튜닝2)", "Soniox 시술명 LLM", "DeepL 시술명 LLM"], rows,
  widths=[2.2, 3.2, 4.4, 3.0, 4.2], size=8.5, cap="표 12. 언어쌍별 뜻 맞음 · 시술명(LLM) 변화")
H2("엔진별 정리")
L(f"**Soniox 튜닝**: 전 지표 상승(뜻 {dpp(s1,s3)} · 시술명 LLM {dpp(n1,n3)} · 기계 {dpp(c1,c3)}), 12쌍 모두 뜻 상승. 수치 변화 없음 · 지연 변화 없음, 비용 약 {m('all','S3','cost_per_run_usd')/m('all','S1','cost_per_run_usd'):.0f}배")
L(f"**DeepL 튜닝1**: 시술명 상승(LLM {dpp(nd1,nd2)} · 기계 {dpp(m('check','D1','names_machine_rate'),m('check','D2','names_machine_rate'))}) 대비 뜻은 {dpp(d1,d2)}만 상승. 지연은 완료 {sec(lat('check','D1','final'))} → {sec(lat('check','D2','final'))}초로 오히려 짧아짐")
L(f"**DeepL 튜닝2**: 뜻 {pc(d3)}(튜닝1 대비 {dpp(d2,d3)} 상승)이나 완료 지연 {sec(lat('check','D3','final'))}초로 가장 느림. 한→광둥어를 처음 지원(단 광둥어→한은 미지원)")
zhk = [BP["zh-Hant-ko"][s]["meaning_rate"] for s in ["D1", "D2", "D3"]]
L(f"대만(번체)→한국어는 DeepL 튜닝 후 하락({pc(zhk[0])} → {pc(zhk[1])} · {pc(zhk[2])}) — 같은 쌍에서 Soniox 는 {pc(BP['zh-Hant-ko']['S1']['meaning_rate'])} → {pc(BP['zh-Hant-ko']['S3']['meaning_rate'])} 상승")
H2("부풀림 확인 (고르는 쪽 대 확인하는 쪽)")
P("단어집을 고르는 데 쓴 문장(고르는 쪽)에서 오른 폭이 확인하는 쪽보다 크면 단어집이 그 문장에 맞춰졌다는 신호. 1차 값도 쪽마다 달라 「1차 → 2차 상승 폭」으로 비교.")
rows = []
for s, base in [("S3", "S1"), ("D2", "D1"), ("D3", "D1")]:
    for lab, key in [("뜻 맞음", "meaning_rate"), ("시술명 LLM", "names_llm_rate")]:
        gs = m("select", s, key) - m("select", base, key)
        gc = m("check", s, key) - m("check", base, key)
        rows.append([NAME[s], lab, f"{pc(m('select',base,key))} → {pc(m('select',s,key))} ({gs*100:+.0f}%p)", f"{pc(m('check',base,key))} → {pc(m('check',s,key))} ({gc*100:+.0f}%p)", f"{(gs-gc)*100:+.0f}%p"])
T(["튜닝 설정", "지표", "고르는 쪽 87 (1차 → 2차)", "확인하는 쪽 87 (1차 → 2차)", "차이(고르는 − 확인하는)"], rows,
  widths=[2.8, 2.4, 4.3, 4.3, 2.8], size=8.5, cap="표 13. 부풀림 확인")
gap = {s: (m("select", s, "names_llm_rate") - m("select", b, "names_llm_rate")) - (m("check", s, "names_llm_rate") - m("check", b, "names_llm_rate")) for s, b in [("S3", "S1"), ("D2", "D1"), ("D3", "D1")]}
L(f"시술명(LLM) 상승 폭 차이(고르는 − 확인하는): Soniox 튜닝 {gap['S3']*100:+.0f}%p · DeepL 튜닝1 {gap['D2']*100:+.0f}%p · 튜닝2 {gap['D3']*100:+.0f}%p")
L("차이가 작음 → 단어집 효과 대부분이 확인하는 쪽에서도 재현됨(과적합 징후 작음). 단 두 문장 이상 나오는 이름 29개는 양쪽에 있어 완전한 외부 검증은 아님")

# ================================================================== 11. 한계와 남은 일
H1("11. 한계와 남은 일")
L("평가 시술명이 모두 단어집에 들어 있음 — 단어집에 없는 새 시술명 성능은 미측정")
L("DeepL 분당 단가 미정 — DeepL 회당 비용 산출 불가(사용 분만 기록: 1차 191분 · 2차 429분)")
L("태국어→한국어 Soniox context 를 한도(8,000 토큰) 때문에 19,000자로 자름 — 이 쌍만 3순위 시술명 일부가 빠진 상태로 측정")
L(f"숫자 지시 1줄 효과 없음 — 수치 Soniox {pc(m('check','S1','numbers_rate'))} → {pc(m('check','S3','numbers_rate'))}(확인하는 쪽), DeepL 도 {pc(m('check','D1','numbers_rate'))} → {pc(m('check','D2','numbers_rate'))} · {pc(m('check','D3','numbers_rate'))}")
L("대만(번체)→한국어 DeepL 하락 원인 미확인")
L("GPT 실제 청구 금액 미입력 — 회당 비용은 길이 × 단가 예상값")
L("합성 음성 기준 — 실제 현장 음성(소음 · 억양 · 겹침)은 미반영")
L("DeepL 튜닝2 는 광둥어→한이 미지원이라 11쌍 기준")

# ================================================================== 부록
LAND()
H1("부록 A. 실제 사용 문구")
P("운영 통키 프롬프트 원문(영어)과 한국어 뜻. 출처: interpret-pwa back/app/service/glossary.py (2026-11-16).")
gen = PROMPT["general"]
ko_gen = {"domain": "분야: 피부과 의원", "topic": "주제: 피부 · 미용 시술 상담", "setting": "상황: 한국인 의원 직원과 외국인 환자의 대면 통역"}
T(["구분", "키", "원문", "한국어 뜻"], [["일반 정보(general)", g["key"], g["value"], ko_gen[g["key"]]] for g in gen],
  widths=[3.2, 2.0, 11.0, 7.0], size=8.5, cap="표 A-1. 일반 정보 3쌍")
ko_txt = ["한국어 화자는 피부과 의원 직원, 상대 언어 화자는 의원 고객임.",
          "한국어 → 상대 언어: 고객이 듣는 말. 직원이 고객에게 하듯 공손하고 정중하게 번역.",
          "상대 언어 → 한국어: 고객이 직원에게 한 말.",
          "여기서 다루는 시술은 수술이 아닌 비수술 미용 시술임."]
T(["번호", "원문(text)", "한국어 뜻"], [[str(i + 1), PROMPT["text"][i], ko_txt[i]] for i in range(4)],
  widths=[1.5, 14.5, 8.2], size=8.5, cap="표 A-2. 설명 글 4문장")
T(["구분", "원문", "한국어 뜻"], [["2차 추가 숫자 지시", PROMPT["tuning_additions"]["text"][0], "숫자 · 단위 · 개수 · 기간을 들은 그대로 두고 바꾸거나 빼지 않음."]],
  widths=[3.2, 14.0, 7.0], size=8.5, cap="표 A-3. 2차 추가 숫자 지시")
inst = PROMPT["text"] + PROMPT["tuning_additions"]["text"]
ko_inst = ko_txt + ["숫자 · 단위 · 개수 · 기간을 들은 그대로 두고 바꾸거나 빼지 않음."]
T(["번호", "DeepL 튜닝2 custom_instructions (나눈 그대로)", "한국어 뜻"], [[str(i + 1), inst[i], ko_inst[i]] for i in range(5)],
  widths=[1.5, 14.5, 8.2], size=8.5, cap="표 A-4. DeepL 튜닝2 지시문 5개 (태국어 · 광둥어 대상은 지시문 없음)")
T(["DeepL 튜닝2 context (줄 단위)", "한국어 뜻"], [
    ["domain: Dermatology clinic", "분야: 피부과 의원"],
    ["topic: Consultation about skin and aesthetic procedures", "주제: 피부 · 미용 시술 상담"],
    ["setting: Face-to-face interpretation between a Korean clinic staff member and a foreign patient", "상황: 한국인 의원 직원과 외국인 환자의 대면 통역"],
], widths=[14.5, 9.7], size=8.5, cap="표 A-5. DeepL 튜닝2 context")

H1("부록 B. 조건별 · 쌍별 실제 적용값")
P("출처: results/full-2/run.json conditions. 글자 수 = 실제 전달한 값. 「없음」 = 해당 쌍에 적용 안 됨(번역 단어집은 태국어 · 광둥어 불가, 미지원 쌍은 실행 안 함).")
rows = []
for p in PAIRS:
    c = RUN2["conditions"][p]
    so = c.get("soniox-3"); d2 = c.get("deepl-2"); d3 = c.get("deepl-3")
    dd_ = d2 or d3
    def gl(x):
        return "없음" if not x or not x.get("glossary") else str(x["glossary"]["entries"])
    rows.append([plabel(p),
                 f"{so['context_chars']:,}" if so else "—", str(so["terms"]) if so else "—", str(so["translation_terms"]) if so else "—",
                 (f"{dd_['spoken_terms']['entries']} / {dd_['spoken_terms']['chars']}" if dd_ else "미지원"),
                 gl(d2) if d2 else "미지원", gl(d3) if d3 else "미지원",
                 (str(d3["translate"]["custom_instructions"]) if d3 else "미지원"),
                 (f"{d3['translate']['context_chars']}" if d3 else "미지원")])
T(["언어쌍", "Soniox context 글자", "인식 단어집 줄", "번역 단어집 줄", "DeepL 인식 단어집 개수 / 글자", "튜닝1 번역 단어집 줄", "튜닝2 번역 단어집 줄", "튜닝2 지시문 개수", "튜닝2 맥락 글자"], rows,
  widths=[2.2, 3.0, 2.6, 2.6, 3.8, 2.8, 2.8, 2.4, 2.4], size=8.5, cap="표 B-1. 쌍별 실제 적용값")

H1("부록 C. 번역 · 인식 단어집 전체")
P(f"tuning-lexicon.json {len(lex_terms)}줄(종류별 표). 표기는 대표 표기(별칭은 데이터 파일 참조). 마지막 칸 = 2차(full-2)에서 그 줄이 들어간 조건 · 쌍의 수(○ n, 들어가지 않으면 빈칸).")
LC = ["zh", "zh-Hant", "yue", "ja", "en", "th"]
for ty in ["시술명", "고민", "부위", "상담어"]:
    H2(f"C-{['시술명','고민','부위','상담어'].index(ty)+1}. {ty} ({lex_cnt[ty]}줄)")
    rows = []
    for t in lex_terms:
        if t["type"] != ty:
            continue
        u = len(t.get("used_full2", []))
        rows.append([t["id"], t["ko"]] + [t["names"].get(l, {}).get("name", "") for l in LC] + [f"○ {u}" if u else ""])
    T(["ID", "ko", "zh", "zh-Hant", "yue", "ja", "en", "th", "2차 사용"], rows,
      widths=[1.5, 3.6, 3.2, 3.2, 3.0, 3.2, 3.2, 3.2, 1.6], size=7.5)

H1("부록 D. 평가 문장 174 원문")
rows = []
for s in sentences:
    d = dr[s["id"]]
    who = ("직원" if s["side"] == "staff" else "고객") + " · " + d["voice"]
    rows.append([s["id"], s["set"], who, s["text"], f"{d['style']} · {d['speed']}" + (f" · 읽기 {len(d['reading'])}" if d["reading"] else "")])
T(["ID", "종류", "화자 · 목소리", "원문", "디렉션(말투 · 속도)"], rows, widths=[1.6, 1.6, 3.2, 14.0, 3.8], size=7.5)

H1("부록 E. 정답 번역 6개 언어")
rows = [[s["id"]] + [tr[s["id"]][l] for l in LC] for s in sentences]
T(["ID"] + [LANG[l] for l in LC], rows, widths=[1.3, 3.9, 3.9, 3.9, 3.9, 4.0, 3.5], size=7)

H1("부록 F. 시술명 240 언어별 정답 · 허용 표기")
P("각 칸 = 정답 표기(첫 번째) / 허용 표기. 빈칸 = 표기를 세우지 못한 자리(기준 없음).")
by = collections.OrderedDict()
for n in NAMES["names"]:
    e = by.setdefault(n["name"], {"s": n["sentences"], "l": {}})
    e["l"][n["lang"]] = " / ".join(n["accepted"])
rows = [[nm, ", ".join(e["s"])] + [e["l"].get(l, "") for l in LC] for nm, e in by.items()]
T(["이름", "문장"] + LC, rows, widths=[3.2, 2.0, 3.4, 3.4, 3.2, 3.4, 3.4, 3.4], size=7)

H1("부록 G. 언어쌍별 전체 지표 (전체 174문장)")
rows = []
for p in PAIRS:
    for s in ORDER:
        r = BP[p][s]
        if r["unsupported"] == r["cells"] + r["unsupported"] or r.get("meaning_rate") is None:
            rows.append([plabel(p), NAME[s], "미지원", "", "", "", "", ""])
            continue
        rows.append([plabel(p), NAME[s], pc(r["meaning_rate"]), pc(r["names_llm_rate"]), pc(r["names_machine_rate"]), pc(r["numbers_rate"]),
                     sec(r["latency_first_s"]["median"], 1), sec(r["latency_final_s"]["median"])])
T(["언어쌍", "설정", "뜻 맞음", "시술명 LLM", "시술명 기계", "수치", "첫 반응(초 · 중앙)", "완료 지연(초 · 중앙)"], rows,
  widths=[2.4, 3.2, 2.4, 2.8, 2.8, 2.4, 3.6, 3.6], size=8)

H1("부록 H. 용어 · 파일 위치")
T(["용어", "뜻"], [
    ["쌍", "방향 + 언어(예: 한→중 = 한국어 음성을 중국어(간체)로 통역)"],
    ["설정", "엔진 + 사전 여부 · 튜닝 조건(Soniox 1차 · Soniox 튜닝 · DeepL 1차 · DeepL 튜닝1 · DeepL 튜닝2 · GPT 1차)"],
    ["확인하는 쪽 / 고르는 쪽", "174문장을 반으로 나눈 것 — 고르는 쪽은 단어집 선택에 사용, 확인하는 쪽은 최종 점수에만 사용"],
    ["인식 단어집 / 번역 단어집", "받아쓰기를 돕는 사전 / 번역 표기를 정하는 사전"],
    ["첫 반응 / 완료 지연", "7-4 정의 참조"],
    ["부분", "뜻 판정에서 일부만 맞음(누락 · 추가 · 부정 뒤집힘 포함)"],
], widths=[5.0, 19.2], size=8.5)
T(["구분", "경로 (eval/ 기준)"], [
    ["숫자 정본", "report/facts.json (생성: report/scripts/build_facts.py)"],
    ["보고서 생성", "report/scripts/build_docx.py → report/tongky-eval-report.docx · report/draft/report.md"],
    ["그림", "report/figures/ (생성: report/scripts/figures.py)"],
    ["1차 결과", "results/full-1/ (sheet · raw · scores.json · summary.json · usage.json · run.json)"],
    ["2차 결과", "results/full-2/ (조건별 값: conditions/ · summary-check.json · summary-select.json)"],
    ["평가 문장 · 정답", "data/ko-sentences.json · ko-translations.json · ko-directions.json"],
    ["시술명 표기", "check/names-by-lang.json · check/decisions.json"],
    ["튜닝 자료", "data/tuning-prompt.json · tuning-lexicon.json · tuning-conditions.json · split-1.json"],
    ["음성", "audio/manifest.json · voice-config.json · audio/<언어>/*.mp3"],
    ["실행 · 채점 스크립트", "scripts/ (run · score · judge · report · tests)"],
    ["엔진 조사", "engine/*.md"],
    ["튜닝 조사", "tuning/survey-1.md · survey-1-data.json · candidates/"],
], widths=[5.0, 19.2], size=8.5)

# ================================================================== 렌더: docx
def render_docx():
    from docx import Document
    from docx.shared import Pt, Cm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.section import WD_ORIENT, WD_SECTION
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    import os
    FONT = os.environ.get("REPORT_FONT", "맑은 고딕")
    doc = Document()
    sec0 = doc.sections[0]
    sec0.page_width, sec0.page_height = Cm(21.0), Cm(29.7)
    for a in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec0, a, Cm(2.5))

    def setfont(style_or_run, size=None, bold=None, color=None):
        f = style_or_run.font
        f.name = FONT
        el = style_or_run._element
        rPr = el.get_or_add_rPr() if hasattr(el, "get_or_add_rPr") else el.rPr
        rf = rPr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts"); rPr.append(rf)
        for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rf.set(qn(k), FONT)
        if size: f.size = Pt(size)
        if bold is not None: f.bold = bold
        if color: f.color.rgb = RGBColor(*color)

    st = doc.styles
    setfont(st["Normal"], 10)
    st["Normal"].paragraph_format.space_after = Pt(3)
    st["Normal"].paragraph_format.line_spacing = 1.25
    for name, size, col in [("Heading 1", 16, (0x1F, 0x3A, 0x5F)), ("Heading 2", 12.5, (0x2A, 0x5D, 0x9A)), ("Heading 3", 11, (0x33, 0x33, 0x33))]:
        setfont(st[name], size, True, col)
        st[name].paragraph_format.space_before = Pt(12 if name != "Heading 1" else 0)
        st[name].paragraph_format.space_after = Pt(5)
        st[name].paragraph_format.keep_with_next = True
    for name in ("List Bullet", "List Bullet 2"):
        setfont(st[name], 10)
        st[name].paragraph_format.space_after = Pt(2)
        st[name].paragraph_format.line_spacing = 1.2

    def shade(cell, hexcolor):
        tcPr = cell._element.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hexcolor)
        tcPr.append(shd)

    def borders(tbl):
        tblPr = tbl._element.tblPr
        b = OxmlElement("w:tblBorders")
        for e in ("top", "left", "bottom", "right", "insideH", "insideV"):
            x = OxmlElement(f"w:{e}")
            x.set(qn("w:val"), "single"); x.set(qn("w:sz"), "4"); x.set(qn("w:space"), "0"); x.set(qn("w:color"), "A6A6A6")
            b.append(x)
        tblPr.append(b)

    def cell_margins(tbl):
        tblPr = tbl._element.tblPr
        mar = OxmlElement("w:tblCellMar")
        for e, w in (("top", 30), ("left", 60), ("bottom", 30), ("right", 60)):
            x = OxmlElement(f"w:{e}"); x.set(qn("w:w"), str(w)); x.set(qn("w:type"), "dxa"); mar.append(x)
        tblPr.append(mar)

    def add_runs(par, text, size=None, bold_all=False):
        parts = text.split("**")
        for i, part in enumerate(parts):
            if not part:
                continue
            r = par.add_run(part)
            setfont(r, size, bold_all or (i % 2 == 1))

    def field(par, instr, placeholder="", size=None):
        def mk(t):
            r = par.add_run(); el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), t); r._r.append(el); return r
        mk("begin")
        r = par.add_run(); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr; r._r.append(it)
        mk("separate")
        rr = par.add_run(placeholder); setfont(rr, size)
        mk("end")

    # 쪽 번호 (첫 구역 바닥글 — 이후 구역은 이어받음)
    fp = sec0.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    field(fp, "PAGE", "1", 9)

    heads = []
    pending_cap = None

    def table(header, rows, widths, size, cap, note, landscape):
        if cap:
            cp = doc.add_paragraph(); add_runs(cp, cap, 9, True)
            cp.paragraph_format.keep_with_next = True; cp.paragraph_format.space_before = Pt(6)
        ncol = len(header)
        tbl = doc.add_table(rows=1, cols=ncol)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        borders(tbl); cell_margins(tbl)
        total = sum(widths) if widths else None
        maxw = 24.2 if landscape else 16.0
        if widths:
            sc = min(1.0, maxw / total)
            ws = [w * sc for w in widths]
        else:
            ws = [maxw / ncol] * ncol
        def fill(row, vals, head=False):
            for i, v in enumerate(vals):
                c = row.cells[i]
                c.width = Cm(ws[i])
                p = c.paragraphs[0]
                p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.1
                add_runs(p, str(v), size, head)
                if head:
                    shade(c, "D9E2F3")
        # 고정 레이아웃 + 열 너비(LibreOffice · Word 모두 열 너비를 따르게)
        lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tbl._element.tblPr.append(lay)
        grid = tbl._element.find(qn("w:tblGrid"))
        for gc, w in zip(grid.findall(qn("w:gridCol")), ws):
            gc.set(qn("w:w"), str(int(w / 2.54 * 1440)))
        fill(tbl.rows[0], header, True)
        trPr = tbl.rows[0]._tr.get_or_add_trPr()
        th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
        for r in rows:
            row = tbl.add_row()
            trPr = row._tr.get_or_add_trPr()
            cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trPr.append(cs)
            fill(row, r)
        if note:
            np_ = doc.add_paragraph(); add_runs(np_, note, 8.5)
            np_.paragraph_format.space_before = Pt(2)
        sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(2)

    landscape = False
    first_h1 = True
    for blk in B:
        k = blk[0]
        if k == "cover":
            for _ in range(5):
                doc.add_paragraph()
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_runs(p, "통키 실시간 통역 엔진 평가 보고서", 26, True)
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run("1차 비교 · 2차 튜닝"); setfont(r, 18, False, (0x2A, 0x5D, 0x9A))
            for _ in range(3):
                doc.add_paragraph()
            for line in ["Soniox · GPT · DeepL × 한국어↔6개 언어 · 평가 문장 174 · 음성 1,218", "", "2026-12-10", "버전 1.0"]:
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r = p.add_run(line); setfont(r, 11)
            doc.add_page_break()
        elif k == "toc":
            p = doc.add_paragraph(); add_runs(p, "목차", 16, True)
            tp = doc.add_paragraph()
            # 필드 결과를 미리 채워 둠(Word 가 열 때 갱신 · 갱신 전에도 장 이름이 보임)
            names = [b[1] for b in B if b[0] == "h1"]
            def mk(t):
                r = tp.add_run(); el = OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"), t); r._r.append(el)
            mk("begin")
            r = tp.add_run(); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = 'TOC \\o "1-2" \\h \\z \\u'; r._r.append(it)
            mk("separate")
            first = True
            for n in names:
                if not first:
                    tp = doc.add_paragraph()
                first = False
                rr = tp.add_run(n); setfont(rr, 10.5)
            mk("end")
            # updateFields
            settings = doc.settings.element
            uf = OxmlElement("w:updateFields"); uf.set(qn("w:val"), "true"); settings.append(uf)
            doc.add_page_break()
        elif k == "h1":
            if not first_h1 and not landscape_just_started[0]:
                doc.add_page_break()
            first_h1 = False
            landscape_just_started[0] = False
            doc.add_heading(blk[1], 1)
        elif k == "h2":
            doc.add_heading(blk[1], 2)
        elif k == "h3":
            doc.add_heading(blk[1], 3)
        elif k == "p":
            p = doc.add_paragraph(); add_runs(p, blk[1])
        elif k == "b":
            p = doc.add_paragraph(style="List Bullet" if blk[2] == 0 else "List Bullet 2"); add_runs(p, blk[1])
        elif k == "t":
            table(blk[1], blk[2], blk[3], blk[4], blk[5], blk[6], landscape)
        elif k == "fig":
            _, n, cap, path = blk
            if USE_FIG and path.exists():
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.keep_with_next = True
                p.add_run().add_picture(str(path), width=Cm(16))
            else:
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                add_runs(p, f"[그림 {n} 자리 — 그림 파일 없음]", 9)
            c = doc.add_paragraph(); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_runs(c, cap, 9)
        elif k == "land":
            s = doc.add_section(WD_SECTION.NEW_PAGE)
            s.orientation = WD_ORIENT.LANDSCAPE
            s.page_width, s.page_height = Cm(29.7), Cm(21.0)
            for a in ("left_margin", "right_margin"):
                setattr(s, a, Cm(2.75))
            s.top_margin = s.bottom_margin = Cm(2.0)
            landscape = True
            landscape_just_started[0] = True
        elif k == "pb":
            doc.add_page_break()
    doc.core_properties.title = "통키 실시간 통역 엔진 평가 보고서 — 1차 비교 · 2차 튜닝"
    doc.core_properties.author = ""
    doc.save(os.environ.get("REPORT_OUT", OUT_DOCX))


landscape_just_started = [False]


# ================================================================== 렌더: md
def render_md():
    out = ["# 통키 실시간 통역 엔진 평가 보고서 — 1차 비교 · 2차 튜닝", "", "2026-12-10 · 버전 1.0 · (docx 와 같은 내용 · 검토용 · build_docx.py 가 생성)", ""]
    for blk in B:
        k = blk[0]
        if k == "h1": out += ["", "## " + blk[1], ""]
        elif k == "h2": out += ["", "### " + blk[1], ""]
        elif k == "h3": out += ["", "#### " + blk[1], ""]
        elif k == "p": out += [blk[1], ""]
        elif k == "b": out.append("  " * blk[2] + "- " + blk[1])
        elif k == "t":
            _, header, rows, w, size, cap, note = blk
            if cap: out += ["", f"**{cap}**", ""]
            out.append("| " + " | ".join(header) + " |")
            out.append("|" + "---|" * len(header))
            for r in rows[:40]:
                out.append("| " + " | ".join(str(x).replace("|", "/").replace("\n", " ") for x in r) + " |")
            if len(rows) > 40:
                out.append(f"| … (총 {len(rows)}행 — docx 부록 참조) |" + " |" * (len(header) - 1))
            if note: out += ["", note]
            out.append("")
        elif k == "fig":
            out += ["", f"![{blk[2]}](figures/{blk[3].name})", f"*{blk[2]}*", ""]
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    render_md()
    render_docx()
    print("ok", OUT_DOCX, OUT_MD)
