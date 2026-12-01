# code 고침 2 — frontend 결과 보고

## 상태: done (미커밋)

- **N1** `backend/day/static/day.js` `resSettle` 끝: 표가 있으면(`[data-day-res-poll]`) 확인(ok) · 실패(kos_failed) 둘 다 `resRefresh()` — KOS 실패 때 표 카드가 반영 대기가 풀린 서버 값으로 다시 그려져 `보내는 중…`에서 앞 단계 모양으로 돌아옴(SPEC 007 ⑧ ②). 그 밖 변경 없음.
- 검증: 예약 JS 테스트 `node --test tests/res-*.test.mjs` **47/47 pass** · Prettier · ESLint · Stylelint 통과 · CSS `build.mjs --check` 같음(도구 = 같은 lock node_modules 잠깐 symlink 후 지움). 화면 pytest 는 바뀐 템플릿 · 라우터 없어 돌리지 않음.
