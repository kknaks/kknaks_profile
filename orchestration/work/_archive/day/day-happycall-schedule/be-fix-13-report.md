# backend 고침 13 — 리베이스 뒤 정형 검증 영수증 재동기화

## 상태: done — `.agents/skills/verify-day-chart/specs/source-map.json` 한 파일만 바뀜(커밋 안 함 · 코디 amend)

## 절차(고침 10 · 12 와 같음 · 트리 = 23b57a7a 깨끗)
- 전: `test_verification_sync` 1 실패(「Formal execution source changed」) 확인.
- `verification_formal evaluate --run-dir .local/verification/chart-formal-fix13` exit 0 → `verification_proof evaluate --run-dir .local/verification/chart-proof-fix13` exit 0 → `verification_maintenance sync … --run-dir .local/verification/chart-sync-fix13` exit 0 → 후보를 지금 source-map(dev 값)과 비교 후 반영.

## 바뀐 값(후보 diff 전부 — **함수 · 저장 AST hash 변화 0**)
- `source_commit`(맨 위 · formal · proof 3곳): `e59a7de63c32f27217fc614731e39633d86e58fe` → **`23b57a7a70ae825472f045b5517250da4aeb4a4c`**(e59a7de6 은 HEAD 조상 — 확인)
- `backend/common/error_codes.py` 파일 hash(2곳): dev `e4d3e4181fdaeca3dda36c715093574b3b54c4c5a550e93917521fe0ec62b65c` → **`dc1553b172c5d2c9cb223f3224d776709c93572334a3a316ed7e1d9a00c9be94`**(우리 오류 코드 4개 — 고침 12 때 값과 같음)
- `overlay_sha256`(formal · proof): dev `{backend/tests/verification/customer_scenario.py: c89f89ac…}` → **`{}`** — 그 파일은 이제 HEAD 에 커밋돼 있음(dev 2148c841 · 작업 트리와 같음 · hash 그대로 c89f89ac…) → 덧씌울 것 없음.
- formal `evaluation_sha256`: `623e7035…a84f` → **`85068711f2365a90736516d80b7ce9b7c6f7c959c64bf8082da752e1c8a82c85`** · `evidence_sha256`: `e2604d5e…dd8` → **`606ddb795ae83d2fde505934a805628793be4fef66be0f88bc7de6b06592a2e4`**
- proof `evidence_sha256`: `a6b0512b…936` → **`a1ff2e242c677cfa0bc425f9d65136eacdfc8544cdcf9712dae87659ab3fcc8d`**
- 의미: enum 멤버 덧붙임 + 기준 commit 이동뿐 · 차트 저장 프로토콜 · 잠금 · 기준 ID 비교 무관 → in sync.

## 검증
- `scripts/test.sh --workers 1 test_verification_sync.py test_verification_formal.py test_verification_maintenance.py` → **55 passed**. 스택 손 안 댐.
