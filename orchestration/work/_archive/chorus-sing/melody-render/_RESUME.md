
# 재개 노트 — melody-render (chorus-sing)

**지금**: researcher 완료(리포트 `research-voicebank.md` · wav `~/.local/share/chorus-sing/out/phrase1.wav` 17.3s · `full.wav` 168.8s) — 사용자 청취 대기
**다음**: 청취 결과 듣고 → BASE-001 → 「정할 것」 13건으로 DEC-001

세팅: `scripts/new-work.sh chorus-sing melody-render` · 설정 SSOT `config/projects/chorus-sing.json`
코디handle: `term_92e292a7-682e-4fd8-87e7-b100f9bf6715` · orca Run `run_174fd72af1c8`(재개 시 `orca orchestration run-use --id run_174fd72af1c8`)

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- 문서: 코디 워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/코러스-악보` (브랜치 `kknaksss/코러스-악보`)
- 코드: 아직 없음 — `kknaksss/chorus-sing`(private · 첫 커밋 `685af35` README·.gitignore) 은 canonical `/Users/kknaks/git/toy_pr2/chorus-sing` 만. 코드 발주 때 `--workers` 추가로 워크트리 생성

## 1. 지금

- [ ] 사용자 청취(phrase1 · full)
- 시험 스크립트 보존본 `~/.local/share/chorus-sing/poc/scripts/synth.py`(원래 워커 scratchpad /private/tmp — 휘발)
- [!] LIEE 약관 3조항 — 사용자 판단 보류(나중에)
- [ ] 리포트 검증 → BASE-001 · DEC-001(사용자) → SPEC → WORK → 코드 워커(config 에 아직 없음 — 그때 추가)
- [!] 섬집아기 PDF·MusicXML 은 저작권 있는 곡·편곡 — 공개 레포(kknaks_profile)에 커밋할지 사용자 결정 전까지 미추적. 코드 레포(private)엔 둘 수 있음

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-11-17 | 코드는 새 private 레포 `kknaksss/chorus-sing`, 문서는 `para/projects/summer-star/chorus-sing/` | 사용자 선택 |
| 2026-11-17 | 프로젝트·레포 이름 `chorus-sing` | 사용자 선택 |
| 2026-11-17 | 첫 단계 = LIEE 보이스뱅크 조사(read-only 워커). TIGER·Nishiren 은 받지 않음 | 사용자 선택 |
| 2026-11-17 | 약관 3조항(포팅 연락 · 생성형 AI · 호스팅)은 뒤로 미루고 실제 합성으로 되는지 먼저 확인 — `research-instructions-2.md` | 사용자 지시 |
| 2026-11-17 | 보이스뱅크 위치 = 레포 밖 `~/.local/share/chorus-sing/voicebanks/` | 코디 기본값(TOS · 커밋 방지) |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| researcher | `term_e55cca6d-5ffb-4ecb-a97f-49c02bc3b6e1` | `task_ff3b01129f1f` | `ctx_43a827d49517` | `melody-render-research-brief.md` | 완료(succeeded · release 처리) |

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- spec PR: —
- code PR: —
- 리포트: `research-voicebank.md`(작성 중)
- 커밋: chorus-sing `685af35` — 레포 시작

## 5. 이력 (최신이 위)

- `2026-11-17` researcher 완료 — LIEE MM2.8 실측 · OpenUtau 08222cb7 · 일회용 synth.py 로 곡 전체 합성 93s(CPU)
- `2026-11-17` 착수 — 사용자 결정 3건, private 레포 생성, config·역할·README, researcher 발주(orca 가 Run 필수로 바뀌어 `run-create` 먼저)

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
