/* 고객 관리(해피콜) 시안 가짜 데이터 — 2026-12-09 기준.
   규칙(시안 가정): KOS 상품 카테고리 「필러」 상품은 귀가 후 D+1 해피콜.
   상품 · 옵션 = 명동점 운영 KOS 실제 상품(getProducts 2026-10-28 수집 · 카테고리 「필러」 — 메인 체크아웃
   reference/2026-12-03-counseling-data/원본/kos-raw/2026-10-28T172138-b5a14ccb). 공개 정보.
   상담실장 = 기준판(가짜 이름) 직원 중 직무 「상담실장」 · 「상담총괄실장」 5명 — 이름은 세 글자로 줄임, 유입 경로 = 기준판 funnel, 체크한 사람 = 기준판 코디. 고객 이름은 개념도 방식 가짜. */
window.HC_TODAY = "2026-12-09";
window.HC_ME = "황윤다"; // 헤더 로그인 직원
window.HC_COUNSELORS = ["황연진", "변은수", "한예안", "어현연", "염안도"];
const FACE = (...o) => ["페이스 필러", o];
const BODY = (...o) => ["바디 필러", o];
const MELT = ["필러 녹임주사", ["히알라제 1SYR"]];
window.HC_ROWS = [
  // 연락기한 12-10 (오늘 귀가)
  { ko: "사토 유키", en: "SATO YUKI", visit: "2026-12-09", items: [FACE("[FACE] 셀레스텔라 1CC", "[애교] 필러 쥬비덤 1CC")], cs: "황연진", fn: "인스타그램", sent: null },
  { ko: "첸 메이", en: "CHEN MEI", visit: "2026-12-09", items: [FACE("[눈밑] 필러 벨로테로 1CC"), BODY("[BODY] 쇄골 필러 에피티크 6CC")], cs: "어현연", fn: "본사_대만", sent: null },
  { ko: "이서연", en: "", visit: "2026-12-09", items: [MELT], cs: "", fn: "홈페이지", sent: null },
  // 연락기한 12-09 (오늘)
  { ko: "왕 리", en: "WANG LI", visit: "2026-12-08", items: [FACE("[FACE] 쥬비덤 1CC")], cs: "변은수", fn: "강남언니", sent: ["제서채", "2026-12-09 10:12"] },
  { ko: "다나카 아이", en: "TANAKA AI", visit: "2026-12-08", items: [FACE("[특수부위] 미간 필러 쥬비덤 1CC")], cs: "한예안", fn: "라인", sent: null },
  { ko: "응우옌 안", en: "NGUYEN ANH", visit: "2026-12-08", items: [BODY("스컬트라 + 무제한 필러 (셀레스텔라)")], cs: "황연진", fn: "페이스북", sent: null },
  { ko: "린 유팅", en: "LIN YUTING", visit: "2026-12-08", items: [FACE("[FACE] 레스틸렌 1CC", "[FACE] 레스틸렌 아이라이트 0.5CC"), MELT], cs: "염안도", fn: "본사_대만", sent: ["엄건지", "2026-12-09 11:40"] },
  { ko: "스즈키 하나", en: "SUZUKI HANA", visit: "2026-12-08", items: [FACE("[FACE] 벨로테로 1CC")], cs: "", fn: "여신티켓", sent: null },
  // 연락기한 12-08 · 12-07 · 12-06 · 12-05 (지난 것 — 밀린 것 섞임)
  { ko: "장 웨이", en: "ZHANG WEI", visit: "2026-12-07", items: [FACE("[애교] 필러 벨로테로 1CC")], cs: "어현연", fn: "틱톡", sent: ["길원서", "2026-12-08 15:03"] },
  { ko: "야마모토 레나", en: "YAMAMOTO RENA", visit: "2026-12-07", items: [BODY("[BODY] 어깨 필러 에피티크 18CC", "[추가옵션] 바디 필러 에피티크 3CC 추가")], cs: "변은수", fn: "라인", sent: null },
  { ko: "박지우", en: "", visit: "2026-12-06", items: [FACE("[FACE] 셀레스텔라 1CC")], cs: "황연진", fn: "지인소개", sent: ["문윤태", "2026-12-07 09:55"] },
  { ko: "황 시위", en: "HUANG SIYU", visit: "2026-12-06", items: [FACE("[특수부위] 눈썹뼈 필러 벨로테로 1CC")], cs: "염안도", fn: "본사_대만", sent: ["제서채", "2026-12-07 14:20"] },
  { ko: "다카하시 미오", en: "TAKAHASHI MIO", visit: "2026-12-05", items: [FACE("[FACE] 쥬비덤 1CC", "[특수부위] 눈꺼풀 필러 쥬비덤 1CC"), BODY("[BODY] 힙 필러 에피티크 120CC")], cs: "한예안", fn: "인스타그램", sent: null },
  { ko: "응우옌 투", en: "NGUYEN THU", visit: "2026-12-04", items: [MELT], cs: "어현연", fn: "유튜브", sent: ["엄건지", "2026-12-05 16:47"] },
];
window.HC_DAYS = 1; // 필러 → D+1
