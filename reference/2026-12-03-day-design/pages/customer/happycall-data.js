/* 고객 관리(해피콜) 시안 가짜 데이터 — 2026-12-09 기준.
   규칙 = 설정 › 해피콜(pages/settings/settings-happycall.html)과 같은 예시:
     기본 해피콜 D+1 · 모든 시술 / 필러 해피콜 D+1 · D+7 · 필러 진료항목(녹이는 주사 뺌) / 쥬비덤 이슈 D+1 ~ D+7 매일 · 눈썹뼈 · 눈꺼풀 필러 쥬비덤 / 바디필러 해피콜 D+3 · 꺼짐(줄 안 생김)
   방문(귀가 대기) 하나 → 걸린 해피콜의 주기마다 날짜가 생기고, 화면 한 줄 = 고객 · 해피콜 날짜(같은 날 여러 해피콜은 한 줄로 묶음).
   방문의 calls = 그날 끝난 시술의 진료항목으로 걸린 해피콜(시안은 손으로 적음). sent = 줄(해피콜 날짜)마다 [체크한 사람, 시각].
   상품 · 옵션 = 명동점 운영 KOS 실제 상품(getProducts 2026-10-28 수집 · 카테고리 「필러」 — 메인 체크아웃
   reference/2026-12-03-counseling-data/원본/kos-raw/2026-10-28T172138-b5a14ccb). 공개 정보.
   상담실장 = 기준판(가짜 이름) 직원 중 직무 「상담실장」 · 「상담총괄실장」 5명 — 이름은 세 글자로 줄임, 유입 경로 = 기준판 funnel, 체크한 사람 = 기준판 코디. 고객 이름은 개념도 방식 가짜. */
window.HC_TODAY = "2026-12-09";
window.HC_ME = "황윤다"; // 헤더 로그인 직원
window.HC_COUNSELORS = ["황연진", "변은수", "한예안", "어현연", "염안도"];
// 설정 › 해피콜(순서 = 설정 목록 순서) — once = D+n 한 번 · daily = D+a ~ D+b 매일
window.HC_SETTINGS = [
  { name: "기본 해피콜", cycles: [["once", 1]], on: true },
  { name: "필러 해피콜", cycles: [["once", 1], ["once", 7]], on: true },
  { name: "쥬비덤 이슈", cycles: [["daily", 1, 7]], on: true },
  { name: "바디필러 해피콜", cycles: [["once", 3]], on: false },
  { name: "방문 리마인드", kind: "리마인드", cycles: [["before", 3]], on: true }, // 관리 › 해피콜/리마인드 샘플과 같은 이름 · 이 목록 데이터엔 아직 리마인드 줄 없음
];
const FACE = (...o) => ["페이스 필러", o];
const BODY = (...o) => ["바디 필러", o];
const MELT = ["필러 녹임주사", ["히알라제 1SYR"]];
const BASE = ["기본 해피콜"];
const FILLER = ["기본 해피콜", "필러 해피콜"];
const JUVI = ["기본 해피콜", "필러 해피콜", "쥬비덤 이슈"];
window.HC_VISITS = [
  // 오늘 귀가 — 줄은 12-10 부터(오늘 목록엔 없음)
  { ko: "사토 유키", en: "SATO YUKI", nat: "일본", visit: "2026-12-09", items: [FACE("[FACE] 셀레스텔라 1CC", "[애교] 필러 쥬비덤 1CC")], cs: "황연진", fn: "인스타그램", calls: FILLER, sent: {} },
  { ko: "첸 메이", en: "CHEN MEI", nat: "대만", visit: "2026-12-09", items: [FACE("[눈밑] 필러 벨로테로 1CC"), BODY("[BODY] 쇄골 필러 에피티크 6CC")], cs: "어현연", fn: "본사_대만", calls: FILLER, sent: {} },
  // 어제 귀가 — D+1 오늘
  { ko: "왕 리", en: "WANG LI", nat: "중국", visit: "2026-12-08", items: [FACE("[FACE] 쥬비덤 1CC")], cs: "변은수", fn: "강남언니", calls: FILLER, sent: { "2026-12-09": ["제서채", "2026-12-09 10:12"] } },
  { ko: "다나카 아이", en: "TANAKA AI", nat: "일본", visit: "2026-12-08", items: [FACE("[특수부위] 눈꺼풀 필러 쥬비덤 1CC")], cs: "한예안", fn: "라인", calls: JUVI, sent: {} },
  { ko: "응우옌 안", en: "NGUYEN ANH", nat: "베트남", visit: "2026-12-08", items: [BODY("스컬트라 + 무제한 필러 (셀레스텔라)")], cs: "황연진", fn: "에이전시_하노이", interp: "베트남어", calls: FILLER, sent: {} },
  { ko: "린 유팅", en: "LIN YUTING", nat: "대만", visit: "2026-12-08", items: [FACE("[FACE] 레스틸렌 1CC", "[FACE] 레스틸렌 아이라이트 0.5CC"), MELT], cs: "염안도", fn: "본사_대만", interp: "중국어", calls: FILLER, sent: { "2026-12-09": ["엄건지", "2026-12-09 11:40"] } },
  { ko: "이서연", en: "", nat: "한국", visit: "2026-12-08", items: [MELT], cs: "", fn: "홈페이지", calls: BASE, sent: {} },
  // 지난 귀가
  { ko: "장 웨이", en: "ZHANG WEI", nat: "중국", visit: "2026-12-07", items: [FACE("[애교] 필러 벨로테로 1CC")], cs: "어현연", fn: "틱톡", calls: FILLER, sent: { "2026-12-08": ["길원서", "2026-12-08 15:03"] } },
  { ko: "야마모토 레나", en: "YAMAMOTO RENA", nat: "일본", visit: "2026-12-07", items: [BODY("[BODY] 어깨 필러 에피티크 18CC", "[추가옵션] 바디 필러 에피티크 3CC 추가")], cs: "변은수", fn: "에이전시_사쿠라", interp: "일본어", calls: FILLER, sent: {} },
  { ko: "황 시위", en: "HUANG SIYU", nat: "대만", visit: "2026-12-06", items: [FACE("[특수부위] 눈썹뼈 필러 벨로테로 1CC")], cs: "염안도", fn: "본사_대만", calls: FILLER, sent: { "2026-12-07": ["제서채", "2026-12-07 14:20"] } },
  // 쥬비덤 이슈 매일 — D+1 은 셋이 한 줄, 오늘(D+4)은 쥬비덤 이슈 하나
  { ko: "다카하시 미오", en: "TAKAHASHI MIO", nat: "일본", visit: "2026-12-05", items: [FACE("[FACE] 쥬비덤 1CC", "[특수부위] 눈꺼풀 필러 쥬비덤 1CC"), BODY("[BODY] 힙 필러 에피티크 120CC")], cs: "한예안", fn: "에이전시_사쿠라", interp: "일본어", calls: JUVI, sent: { "2026-12-06": ["문윤태", "2026-12-06 10:05"], "2026-12-07": ["문윤태", "2026-12-07 09:58"], "2026-12-08": ["길원서", "2026-12-08 11:21"] } },
  { ko: "응우옌 투", en: "NGUYEN THU", nat: "베트남", visit: "2026-12-04", items: [MELT], cs: "어현연", fn: "유튜브", calls: BASE, sent: { "2026-12-05": ["엄건지", "2026-12-05 16:47"] } },
  // 기간 요약(5판) — 기한 지난 미발송 · 상담실장 분포가 보이게 보탬
  { ko: "리우 징", en: "LIU JING", nat: "중국", visit: "2026-12-06", items: [FACE("[애교] 필러 쥬비덤 1CC")], cs: "변은수", fn: "본사_대만", calls: FILLER, sent: {} },
  { ko: "모리 사키", en: "MORI SAKI", nat: "일본", visit: "2026-12-05", items: [MELT], cs: "염안도", fn: "라인", calls: BASE, sent: {} },
  { ko: "김하은", en: "", nat: "한국", visit: "2026-12-08", items: [FACE("[FACE] 레스틸렌 1CC")], cs: "변은수", fn: "인스타그램", calls: FILLER, sent: {} },
  // 필러 D+7 만 오늘 — D+1(12-03)은 기본 + 필러 한 줄로 발송
  { ko: "박지우", en: "", nat: "한국", visit: "2026-12-02", items: [FACE("[FACE] 셀레스텔라 1CC")], cs: "황연진", fn: "지인소개", calls: FILLER, sent: { "2026-12-03": ["문윤태", "2026-12-03 09:55"] } },
];

/* 고객 상세(7판 데이터 · 8판은 사이드 「상세」 탭) — 고객 이름 누름. 원천 칸(코드 dev 1a3741e8)만: customer · customer_memo · visit · visit_task · funnel · agency · staff.
   값은 전부 가짜(이름 · 번호 · 메모 본문). 시술 · 상품 이름은 위 KOS 상품 이름. 특이사항(customer_notes) · 주민번호 · 여권번호는 넣지 않는다.
   방문의 유입(visit.funnel_id = 위 fn)이 없으면 고객 유입(funnel) → funnel 이 에이전시의 funnel 과 같으면 에이전시 이름.
   방문의 통역(visit.interpreter_language_code) = 위 interp. history = 이번 해피콜 방문 말고 지난 방문(날짜 · 상품 + 옵션). */
window.HC_AGENCIES = [
  { name: "사쿠라 트래블", funnel: "에이전시_사쿠라" },
  { name: "하노이 뷰티투어", funnel: "에이전시_하노이" },
];
window.HC_DOCTORS = ["황윤다", "곽준한", "나나지"];
// memos = [본문, 중요, 작성자, 작성 시각] · sns = [종류, 아이디] · phone = [국가번호, 번호] · gender = 여/남 · isNew = 초진(true)/재진(false)
window.HC_CUSTOMERS = {
  "다카하시 미오": { gender: "여", birth: "1994-05-21", chart: "12345", isNew: false, phone: ["+81", "90-1234-5678"], phone2: ["+82", "10-2045-7781"], email: "mio.t@example.jp", sns: ["LINE", "mio_tkhs"], lang: "일본어", mkt: true, info: true, funnel: "에이전시_사쿠라", doctor: "황윤다", counselor: "한예안",
    memos: [["눈꺼풀 붓기 문의 — 냉찜질 안내함", true, "문윤태", "2026-12-06 10:08"], ["귀국 12-12 · 이후 LINE 으로 연락 원함", false, "한예안", "2026-12-05 17:40"]],
    history: [["2026-06-14", [FACE("[FACE] 셀레스텔라 1CC")]], ["2026-09-02", [FACE("[애교] 필러 쥬비덤 1CC"), MELT]]] },
  "이서연": { gender: "여", birth: "1998-11-03", chart: "12402", isNew: true, phone: ["+82", "10-3381-0942"], phone2: null, email: "", sns: null, lang: "한국어", mkt: false, info: true, funnel: "홈페이지", doctor: "곽준한", counselor: "", memos: [], history: [] },
  "린 유팅": { gender: "여", birth: "1990-02-11", chart: "11873", isNew: false, phone: ["+886", "912-345-678"], phone2: null, email: "yuting.lin@example.tw", sns: ["WeChat", "lin_yt0211"], lang: "중국어", mkt: true, info: false, funnel: "본사_대만", doctor: "나나지", counselor: "염안도",
    memos: [["오후 2시 이후 통화 가능", true, "염안도", "2026-12-08 18:02"], ["녹임주사 뒤 멍 — 사진 받음", false, "엄건지", "2026-12-08 16:15"], ["다음 방문 3월 예정", false, "염안도", "2026-10-20 15:31"], ["통역 중국어 필요", false, "제서채", "2026-07-05 11:12"], ["가족 동반 방문", false, "길원서", "2026-04-18 13:47"]],
    history: [["2026-03-02", [FACE("[FACE] 레스틸렌 1CC")]], ["2026-04-18", [FACE("[눈밑] 필러 벨로테로 1CC")]], ["2026-07-05", [FACE("[애교] 필러 쥬비덤 1CC"), BODY("[BODY] 쇄골 필러 에피티크 6CC")]], ["2026-09-14", [MELT]], ["2026-10-20", [FACE("[FACE] 레스틸렌 아이라이트 0.5CC")]]] },
  "사토 유키": { gender: "여", birth: "1996-08-30", chart: "12510", isNew: true, phone: ["+81", "80-2233-4410"], phone2: null, email: "", sns: ["LINE", "yuki_sato830"], lang: "일본어", mkt: true, info: true, funnel: "인스타그램", doctor: "황윤다", counselor: "황연진", memos: [], history: [] },
  "첸 메이": { gender: "여", birth: "1992-12-01", chart: "12511", isNew: true, phone: ["+886", "933-120-554"], phone2: null, email: "chenmei@example.tw", sns: null, lang: "중국어", mkt: false, info: false, funnel: "본사_대만", doctor: "곽준한", counselor: "어현연", memos: [], history: [] },
  "왕 리": { gender: "여", birth: "1989-03-17", chart: "12077", isNew: false, phone: ["+86", "138-0013-2471"], phone2: null, email: "", sns: ["WeChat", "wangli_0317"], lang: "중국어", mkt: true, info: true, funnel: "강남언니", doctor: "황윤다", counselor: "변은수",
    memos: [["통화보다 WeChat 선호", false, "변은수", "2026-12-08 15:20"]], history: [["2026-08-22", [FACE("[FACE] 쥬비덤 1CC")]]] },
  "다나카 아이": { gender: "여", birth: "1993-07-09", chart: "12230", isNew: false, phone: ["+81", "90-5521-0087"], phone2: null, email: "ai.tanaka@example.jp", sns: ["LINE", "tanaka_ai"], lang: "일본어", mkt: true, info: true, funnel: "라인", doctor: "나나지", counselor: "한예안", memos: [], history: [["2026-10-03", [FACE("[FACE] 셀레스텔라 1CC")]]] },
  "응우옌 안": { gender: "여", birth: "1997-01-25", chart: "12488", isNew: true, phone: ["+84", "912-334-501"], phone2: ["+82", "10-7712-3390"], email: "", sns: ["KakaoTalk", "anh_ng97"], lang: "베트남어", mkt: false, info: true, funnel: "에이전시_하노이", doctor: "곽준한", counselor: "황연진",
    memos: [["에이전시 담당자 통해 연락", true, "황연진", "2026-12-08 12:05"]], history: [] },
  "장 웨이": { gender: "남", birth: "1988-10-12", chart: "11950", isNew: false, phone: ["+86", "139-2210-8845"], phone2: null, email: "", sns: ["WeChat", "zw_1012"], lang: "중국어", mkt: false, info: false, funnel: "틱톡", doctor: "황윤다", counselor: "어현연", memos: [], history: [["2026-05-30", [FACE("[애교] 필러 벨로테로 1CC")]]] },
  "야마모토 레나": { gender: "여", birth: "1995-04-02", chart: "12399", isNew: false, phone: ["+81", "70-4410-2298"], phone2: null, email: "rena.y@example.jp", sns: ["LINE", "rena_ymmt"], lang: "일본어", mkt: true, info: true, funnel: "에이전시_사쿠라", doctor: "나나지", counselor: "변은수",
    memos: [["에이전시 통해 다음 예약 원함", false, "변은수", "2026-12-07 16:44"]], history: [["2026-08-09", [BODY("[BODY] 어깨 필러 에피티크 18CC")]]] },
  "황 시위": { gender: "여", birth: "1991-09-19", chart: "12114", isNew: false, phone: ["+886", "955-018-220"], phone2: null, email: "", sns: ["LINE", "siyu_h"], lang: "중국어", mkt: true, info: false, funnel: "본사_대만", doctor: "황윤다", counselor: "염안도", memos: [], history: [] },
  "응우옌 투": { gender: "여", birth: "1999-06-06", chart: "12301", isNew: false, phone: ["+84", "987-220-114"], phone2: null, email: "thu.ng@example.vn", sns: null, lang: "베트남어", mkt: false, info: true, funnel: "유튜브", doctor: "곽준한", counselor: "어현연", memos: [], history: [] },
  "리우 징": { gender: "여", birth: "1994-02-28", chart: "12350", isNew: false, phone: ["+86", "135-8802-6631"], phone2: null, email: "", sns: ["WeChat", "liujing94"], lang: "중국어", mkt: true, info: true, funnel: "본사_대만", doctor: "나나지", counselor: "변은수", memos: [], history: [] },
  "모리 사키": { gender: "여", birth: "1990-11-15", chart: "12011", isNew: false, phone: ["+81", "90-8873-1102"], phone2: null, email: "", sns: ["LINE", "saki_mori"], lang: "일본어", mkt: false, info: false, funnel: "라인", doctor: "황윤다", counselor: "염안도", memos: [], history: [] },
  "김하은": { gender: "여", birth: "2000-03-08", chart: "12455", isNew: false, phone: ["+82", "10-4402-1187"], phone2: null, email: "haeun.k@example.kr", sns: ["KakaoTalk", "haeun_0308"], lang: "한국어", mkt: true, info: true, funnel: "인스타그램", doctor: "곽준한", counselor: "변은수", memos: [], history: [] },
  "박지우": { gender: "남", birth: "1987-12-24", chart: "11762", isNew: false, phone: ["+82", "10-9021-5530"], phone2: null, email: "", sns: null, lang: "", mkt: false, info: true, funnel: "지인소개", doctor: "", counselor: "황연진", memos: [], history: [] },
};
