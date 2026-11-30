# [app] SPEC-013 WP-2 — 앱 걷어 내기 · 상태 한 벌

앞 브리프 `phub-consult-upgrade-app-brief.md` 규칙 그대로(커밋 0 · `.env` 안 고침 · 18105 · 18222 손대지 않음 · 메인 체크아웃 수정 0 · 키 · 가격 숫자 출력 0 · 말 꼴 규칙 0). 이번 범위는 브리프 §5 를 넓혀 **작업 워크트리 전체**다.

`W=/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담/orchestration/work/phub-consult-upgrade`

## 읽을 것
- `$W/SPEC-013-consult-topic-update.md`(0.1.2) — §3(걷어 낼 것 · 3-3 객체 142 줄 · 3-4 없어지는 칸 · 3-5 3차 프롬프트) · §4 D6 ~ D10 · §6-1 장부 꼴 · §7 WP-2
- `$W/wp1-report.md`(끊기는 곳 표) · `$W/review-wp1.md`(PASS · P2 7) · `$W/review-spec-013-r3.md`(P2 1)

## 할 일
1. SPEC §7 WP-2 범위 전부: §3 지움 · 1차 몫 줄 걷기 · `state.py` · `site_filter.py` 지움 · 객체 읽던 142 줄 → 주제 보기 · §3-4 소비처 전환 · 3차 프롬프트 14 줄 · `kos_block` 표지 · D6 ~ D10 · 장부 꼴(§6-1 · `score.py` 0 줄 변경) · `consult.zero` · `understand.changed[]`.
2. 같이 닫을 것:
   - review-wp1 **P2-1**(`topics` 칸이 없거나 list 가 아니면 D1 깨짐 → 재호출 → 또 깨지면 앞 목록) · P2-2(표지 이름 · 자리를 SPEC 대로) · P2-3(한도 밖 주제 다시 붙이기) · P2-4(깨질 시험 목록) · P2-6(시험 보탬).
   - review-spec-013-r3 P2: `kos_block` 은 **줄 번호가 아니라 표지 이름으로 찾아** 지운다(`excluded` 줄은 남김).
   - wp1 미결 2(`PICK_HEADER_EXTRA` 안 쓰는 키) · 3(`fetch_read.py` 기본값 `targets` → `subjects`).
3. 옛 계약 시험(`test_v04_verify` 등)은 새 계약에 맞게 고치거나 지운다 — 지운 목록 · 까닭을 리포트에.
4. **끝 조건(SPEC WP-2)**:
   - 줄 수 전 → 후 표.
   - 새 코드로 시나리오 **S03 1 회**: `$W/quality/run.py --port <빈 포트 · 18222 · 18105 아님> --runs 1 --only S03 --app <작업 워크트리> --ledger-dir <네 scratchpad>` → `$W/quality/score.py` 가 S03 기준 칸을 모두 판정(na 0 · 오류 0). 허브 = stg(프로세스 env 로만 · gold `8f65957f`). `quality/out/` 은 git 제외 — 그대로 둬도 된다.
   - 재현 conv `376daf0bd919440b` T8 재생 1 회(실물 · T7 뒤 주제 목록 꼴로) → 통과 꼴 = 울쎄라 · 보톡스 둘 다 주제에 남고, 보톡스가 0 이면 `zero.values` 에 들고 목록은 앞 목록(held) · 아니면 보톡스 진료항목이 목록에.
   - 검증: `uv run ruff check <만진 파일>` · `uv run pytest -q tests/` 는 **이 WP 끝에 한 번**(깨진 것은 이번 변경 탓 / 무관 구분).
5. 리포트 `$W/wp2-report.md`.

## 막히면
규칙을 더해 막지 말고 코디에게 물어라(브리프 §9 질문 명령).

## 보고
앞 브리프 §9 두 명령(subject 「app 완료: WP-2」).
