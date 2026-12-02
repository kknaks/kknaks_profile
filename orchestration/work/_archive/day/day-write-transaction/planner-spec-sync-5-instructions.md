# [planner] spec-sync 5 — 검수 8 FAIL Z2 한 줄

같은 워크트리 · #977. `review-doc-8-report.md`(같은 폴더) Z2: `products/day/20-spec/spec-003*.md:574` conflict 「앱도 미정 · 정해지지 않음」 줄을 Z1 의 003:575 와 같은 꼴로 긋고 닫힌 글자를 가리키게(한 줄). 그 뒤 「미정」 · 「정해지지 않음」 · 「비어」 · 「OQ-W-5」 · 「OQ-66」 · 「UNSET」로 `products/day/20-spec/` 를 grep 해 토스트 · 오류 글자를 말하는 살아 있는 줄 0 확인(보고에 패턴별 수). lint `--strict` ERROR 0 → 커밋 · push(#977). 완료 보고 두 채널(subject 「planner 완료: spec-sync 5」 · 보고는 본문 한 줄).
