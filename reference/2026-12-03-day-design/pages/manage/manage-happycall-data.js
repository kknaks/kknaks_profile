/* 관리 › 해피콜/리마인드 시안 가짜 데이터 — day-happycall 3판(2026-12-11).
   목록 = 2판(설정 › 해피콜) 넷 + 리마인드 하나. 진료항목 12행 = 2판 결과 표 그대로(명동점 KOS 「필러」 상품 — 공개 정보).
   kind: "해피콜"(방문 후 n일) · "리마인드"(방문 n일 전) · days = 주기 숫자들 · items = null 이면 모든 시술, 배열이면 고른 진료항목 id. */
window.HCS_ITEMS = [
  // id, 표기명, 진료항목명, 시술, 기기, 약물, 용량 및 단위 ("" = 값 없음)
  { id: 1, name: "목주름필러 벨로테로 1cc", sub: "목주름필러 벨로테로", proc: "목주름필러", device: "", drug: "벨로테로", unit: "1cc" },
  { id: 2, name: "얼굴필러 수입 1cc", sub: "얼굴필러 수입", proc: "풀페이스필러", device: "", drug: "수입", unit: "1cc" },
  { id: 3, name: "필러 녹이는 주사 1부위", sub: "필러 녹이는 주사 1부위", proc: "필러제거주사(필녹주)", device: "", drug: "히알라제", unit: "" },
  { id: 4, name: "바디필러 에피티크 추가 3cc", sub: "바디필러 에피티크 추가", proc: "바디필러", device: "", drug: "에피티크", unit: "3cc" },
  { id: 5, name: "힙필러 에피티크 120cc", sub: "힙필러 에피티크", proc: "힙필러", device: "", drug: "에피티크", unit: "120cc" },
  { id: 6, name: "쇄골필러 에피티크 6cc", sub: "쇄골필러 에피티크", proc: "쇄골필러", device: "", drug: "에피티크", unit: "6cc" },
  { id: 7, name: "어깨필러 에피티크 18cc", sub: "어깨필러 에피티크", proc: "어깨필러", device: "", drug: "에피티크", unit: "18cc" },
  { id: 8, name: "바디필러 셀레스텔라 무제한", sub: "바디필러 셀레스텔라 무제한", proc: "바디필러", device: "", drug: "셀레스텔라", unit: "" },
  { id: 9, name: "눈썹뼈필러 벨로테로 1cc", sub: "눈썹뼈필러 벨로테로", proc: "눈썹필러", device: "", drug: "벨로테로", unit: "1cc" },
  { id: 10, name: "눈썹뼈필러 쥬비덤 1cc", sub: "눈썹뼈필러 쥬비덤", proc: "눈썹필러", device: "", drug: "쥬비덤", unit: "1cc" },
  { id: 11, name: "눈꺼풀필러 벨로테로 1cc", sub: "눈꺼풀필러 벨로테로", proc: "눈꺼풀필러", device: "", drug: "벨로테로", unit: "1cc" },
  { id: 12, name: "눈꺼풀필러 쥬비덤 1cc", sub: "눈꺼풀필러 쥬비덤", proc: "눈꺼풀필러", device: "", drug: "쥬비덤", unit: "1cc" },
];

window.HCS_LIST = [
  { kind: "해피콜", name: "기본 해피콜", desc: "", days: [1], items: null, on: true },
  { kind: "해피콜", name: "필러 해피콜", desc: "필러 시술 뒤 붓기 · 멍 확인", days: [1, 7], items: [1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12], on: true },
  { kind: "해피콜", name: "쥬비덤 이슈", desc: "", days: [1, 2, 3, 4, 5, 6, 7], items: [10, 12], on: true },
  { kind: "해피콜", name: "바디필러 해피콜", desc: "", days: [3], items: [4, 5, 6, 7, 8], on: false },
  { kind: "리마인드", name: "방문 리마인드", desc: "", days: [3], items: null, on: true },
];
