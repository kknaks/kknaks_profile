
# 재개 노트 — textbook-v1 (skin-textbook)

**지금**: v0.2 docx · PDF 299 쪽(12-03 21:00 · 그림 정리 · 다시 그림 16 · 「그림 근거」 인쇄 제외) · 코디 렌더 전수 확인 85 장 · 사용자 확인 대기 · 교과서 레포 미커밋
**다음**: 사용자 샘플 OK → 전체 docx v0.1 · 렌더 검사 → 책 전체 검사 · 부록 B · 병원 확인 목록 · WARN 정리

세팅: `scripts/new-work.sh skin-textbook textbook-v1` · 설정 SSOT `config/projects/skin-textbook.json`
코디handle: `term_3cc6d983-a7fd-4e1f-afc1-860d43bde152`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- `book`: `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1` (branch `kknaksss/textbook-v1`, base `origin/main` → PR `main`)
- 코디: `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗` (프로필 — 작업 문서만)

## 1. 지금

흐름: 장 집필(claude) → check.py → codex 장 검수(`review-ch-NN.md`) → FAIL 이면 같은 집필 터미널에 고침 브리프(`fix-NN-rK`) → 재검수. 그림은 `[그림 요청]` 오면 codex 그림 워커.

- [x] 집필 끝: 15 장 + 부록 전부(12-03 오후)
- [x] **15 장 + 부록 전부 통과(12-03)**: 01(r2 PASS · WARN 1 묶음) · 08(r4 PASS · WARN 2 · 이견 집필 쪽 맞음) · 00(r3 PASS · WARN 1 묶음) · 14(r2 PASS · WARN 3) · 13(r2 PASS · WARN 4) · 07(r2 PASS · WARN 1) · 10(r2 PASS · WARN 1) · 11(r2 PASS · WARN 2) · 09(r3 PASS · WARN 3 병원 확인) · 05(r4 PASS · WARN 1) · 12(r2 PASS) · 03(r3 PASS · WARN 3) · 06(r2 PASS · WARN 24) · 부록 _shared(r1 PASS · WARN 7) · 02(r2 PASS · WARN 3) · 04(r1 FAIL 8 → r2 FAIL 1 → 코디가 원문 확인으로 기각 — 제조사 페이지 실제 「실온(1~30℃)」 · codex 오독 · WARN 만 남음)
- [~] 장 검수 · 고침 중: 00(고침) · 01(검수) · 02(고침) · 03(r2 검수) · 05(고침) · 06(검수) · 08(검수) · 09(검수) · 12(검수)
- [!] codex 검수도 틀린다 — 이견이 오면 코디가 원문을 직접 연다(04 F05 · F01 둘 다 집필 쪽이 맞았다)
- [x] 그림 끝: 00(3) · 01(6) · 02(3) · 04(1) / [~] 05(2) · 06(1)
- [!] 목차 확인 필요(병원 확인 거리): 2-2 릴리이드M(피부 허가 없음) · 하이주(관절강 주사만 허가) · 힐로웨이브(식약처 HILOWAVE = 가교 HA · 같은 제품인지) · 9-2 제네시스 토닝(피코라이트블랙은 피코초 펄스뿐 — 실제 펄스) · 1-6 큐레이션 구성
- [!] 그림 품질: 0-1 피부 층 그림 — 진피 띠와 유두 · 그물진피 라벨이 어긋나 보이고 침샘 자리가 실제와 다름 → 00 장 검수 결과 보고 REQUESTS 고침
- [x] 허브 그림 넣기(원리 48 · 방법 47) · 새 원리 그림 10 · 그림 검수 a(FAIL 2 고침) · b(FAIL 8 — 그림 뺌) 끝(12-03)
- [x] docx 빌드 · 샘플 확인 · 라벨 「효과 시기」 · **전체 v0.1 docx · PDF 317 쪽**(여백 30%↑ 0 · 잘린 표 0 · 빠진 그림 0 · 12-03 17:25)
- [ ] 책 전체 검사 · 부록 B 연결표
- [!] zsh 함정: 명령 앞 `> 파일` 단독은 cat 대기로 멈춘다 · 셸 `sleep` 도 멈춘다 → python time.sleep · 배정은 scratchpad `disp.py` · 터미널은 `mk.sh` · codex 시작 창은 `codex_ready.py`

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-03 | 상담 보조 도구는 보류. **시술 교과서를 먼저 만든다** — 사용자가 시술 · 답이 맞는지 판단할 수 있게 공부용 | 사용자 「상담 안할거고 일단 교과서 먼저」 |
| 2026-12-03 | **범위 = 명동점 진료항목 324**(KOS 11-19 스냅샷 · 매핑 `clinic_chat/data/kos/myeongdong-mapping-20261120-v3.json`). KK · KS · 셀코어 제외. 팩 · 회원권 제외. 마취는 부록 A | 사용자 「KK, KS, 셀코어 빼도 될거 같아」 · 코디 제안(팩 · 회원권 · 마취) |
| 2026-12-03 | **계층 기준**: 부 = 수단(주사 · 에너지 기기 · 관리 · 기법) / 장 = 원리(무엇이 조직에 작용하나) / 절 = 작동 방식(같은 원리 안에서 닿는 층 · 방식) / 항 = 8 칸을 채우는 단위 | 사용자 「계층화가 이상한데 · 초음파도 제품 특성별로」 |
| 2026-12-03 | **항 단위 규칙**: 원리 · 설계가 다르면 [제품]이 항(리쥬란 ↔ 쥬베룩 · 울쎄라 ↔ 슈링크). 약은 같고 놓는 곳이 다르면 [시술]이 항(톡신 주름 · 윤곽 · 스킨 · 다한증 · 침샘). 차이가 작으면 표 하나(톡신 브랜드 4 종) | 사용자 「쥬베룩 리쥬란 다른데 제품 차이 간단히 적으면 안 된다」 · 「주름 스킨 다한증 다 다른 보톡스」 |
| 2026-12-03 | **항 8 칸**: ① 원리 ② 닿는 층 ③ 적응증(고민 · 부위) ④ 성분 · 설계(무엇으로 만들었나 · 기기 사양) ⑤ 양의 단위(unit · cc · 샷 · kJ · J/cm²) ⑥ 효과(나타나는 때 · 지속 · 다시 받는 주기) ⑦ 부작용 · 금기 ⑧ 같이 받는 · 같이 받으면 안 되는 시술. **절 끝에 같은 칸으로 비교표** | 코디 제안(사용자 「응」) · ④는 「제품 차이 간단히 안 됨」 반영으로 바꿈 |
| 2026-12-03 | **문체**: 교과서 어투 평서(「~이다」 · 「~한다」) · 개조식 · **의문문 금지**(「?」 · 「~까」 · 「~나요」 0) | 사용자 지시 |
| 2026-12-03 | **출처**: 모든 항목에 출처. 출처 없는 문장은 넣지 않는다. 확인 못 한 것은 「확인 필요」로 남긴다(지어 넣지 않는다). 출처 우선순위 = 식약처 허가사항 · 제조사 공식 자료(IFU · 사양) · 논문 · 교과서 · 허브 원장. 병원 광고 · 블로그는 출처로 쓰지 않는다 | 사용자 「이게 맞는 시술인지 판단을 못해서」 · 우선순위는 코디 기본값 |
| 2026-12-03 | **역할**: 코디 총괄(목차 · 배분 · 기계 검사 · PDF · 보고) / 집필 = claude opus 워커 **장별 병렬**(장끼리 안 겹침) / 그림 = codex, 집필 중 필요할 때 호출 / 검수 = codex(내용 · 어투 · 개조식 · 그림 일치) | 사용자 「각장 마다 병렬로 · 이미지 필요하면 코덱스 · 검수는 코덱스」 |
| 2026-12-03 | **보관**: 본문 · 그림 · 기기 사진 · PDF = 비공개 레포 `kknaksss/skin-textbook`. 프로필(공개)에는 작업 문서 · 회고만. `kknaks` 계정은 gh 로그인(kknaksss)에 레포 생성 권한이 없어 `kknaksss` 에 만듦 | 사용자 「새 private 레포」 |
| 2026-12-03 | **출력물**: 원본 md → pandoc → HTML(A4 인쇄 CSS) → Chrome headless → PDF. 버전마다 PDF(v0.1 · v0.2 …) | 사용자 「출력물 형태로 관리」 · 도구는 코디 기본값(pandoc · Chrome 있음 · weasyprint 없음) |
| 2026-12-03 | **기기 사진**: `/Users/kknaks/Downloads/시술기기_이미지_정리 2/1_더데이랩스_사용중/` 만 쓴다(76 장). `2_샘플_우스킨_사용중지` 는 안 쓴다. 명동점 기기 23 중 17 맞음(BBL HERO = 「BBL히어로.jpg」 포함) · 없음 6(CO2 · 이온자임 · 이온토 · 크라이오셀 · 포트라 · 플래티넘PTT) → 자리 표시 | 사용자 「기기 이미지는 여기 있으면 찾아서 넣고」 · 사진 매칭은 코디 대조(파일 이름 NFC 정규화) |
| 2026-12-03 | **교과서 레포 구조**: `book/NN-<장>/`(장 머리 `index.md` + 항 파일 + `img/`) · `book/_shared/`(용어 · 부록) · `scripts/`(빌드 · 기계 검사) · `styles/`(인쇄 CSS) · `dist/`(PDF) | 코디 기본값 — 장별 병렬이 파일을 안 겹치게 |
| 2026-12-03 | **SPEC-001 정할 것 15 — 코디 기본값**: ①부 배정 = 0 기초 · 1부 주사 1~6장 · 2부 에너지 기기 7~11장 · 3부 관리 · 기법 12~14장 ②항 1 개 절은 비교표 생략 ③0-1 에 「부속 구조」(땀샘 · 피지샘 · 모낭 · 혈관 · 신경 · 침샘 · 골막)를 더해 넓힌다 — ② 닿는 층은 0-1 이름만 ④한 절 안 제품 나열은 장 집필자가 D4 규칙(성분 · 설계가 다르면 항, 같은 기기의 모드 · 같은 성분의 라인업이면 한 항 + 라인업 표)으로 정하고 index.md 에 근거 한 줄 ⑤0 장 · 부록은 8 칸 없이 절 제목 자유 · 개조식 · 각주 · 문체 규칙은 같다 ⑥부록 A 마취 · C 용어 = `_shared` 집필 워커 / B 연결표 = 코디가 장 index 배정표를 모아 빌드 스크립트로 만든다 ⑦③ 적응증은 「허가 적응증」 · 「그 밖의 쓰임」 하위 줄로 나눈다 ⑧열 수 없는 출처(유료 논문 · 종이 책)는 쓰되 각주에 `(초록만 확인)` · `(원문 미열람)` 을 붙이고 검수는 WARN · 허브 원장은 보조 출처(단독 출처 금지) ⑨책 전체 검사(장 사이 참조 · 용어)는 모든 장이 끝난 뒤 코디가 1 회 ⑩SNS · 동영상도 금지 출처 ⑪그림 = svg 우선 · 비트맵은 png 가로 1600px 이상 ⑫「?」 항이 다른 장으로 옮겨지면 사진도 따라간다 ⑬WARN 은 코디가 목록으로 사용자에게 보이고 장은 진행 ⑭그림 속 글자 = 한국어 ⑮1-0 약 항 kind = 제품 | 사용자 「빨리」 · 결정은 기본값 통보(메모리 규칙) |
| 2026-12-03 | **K1 · 항 배정**: 항 `hub` = 그 항에 배정한 진료항목들의 매핑 `items[].hub.procedure_codes` · `products[].name` 합집합 / `title` = 항이 다루는 제품 · 시술 이름(baseline 표기) / 진료항목 하나가 여러 항에 걸치면(묶음 상품) 배정 행을 항마다 하나씩 두고 hub 값은 걸친 항마다 합집합에 넣는다 | SPEC 검수 W01 · SPEC §11 #16 · #17 — 코디 기본값 |
| 2026-12-03 | **원리가 목차와 다르게 나온 항은 장을 옮기지 않는다** — 라라젯(바늘 없는 분사 + 부압) = 13-1 절 이름을 「주입기 · 분사기」로 넓힘 · 플래티넘PTT(백금 나노입자 + 레이저 광열) · 크라이오셀(냉각 + 이온 도입) = 11 장 유지 + ① 첫 줄에 가까운 장 참조 · 9-2 제네시스 · 2-2 릴리이드M · 하이주 · 힐로웨이브 = 제자리 + 〔확인 필요〕. 장 사이 정리는 책 전체 검사 때 | 병렬 집필 중 장 이동은 다른 장과 엇갈림 — 코디 기본값 |
| 2026-12-03 | **출력 = md → docx**(원본 md 그대로 · 공식 docx 스킬 · LibreOffice 렌더 검사). 제목 단계: 부 = 부 표지(새 쪽) · 장 = 제목 1(새 쪽) · 절 = 제목 2 · 항 = 제목 3 · 8 칸 = 제목 4. 목차 = 부 · 장 · 절 · 항(쪽 번호). 항마다 새 쪽 금지. 그림 높이 쪽 절반 이하. 렌더 검사: 아래 여백 30% 넘는 쪽 · 잘린 표 · 빠진 그림 0 | 사용자 「md - docx 순 · 목차도」 · 「아래 여백 걱정」 |
| 2026-12-03 | **허브 그림 사용**: 항마다 ① 원리 = 허브 원리 그림(MEC · 시술 코드 `procedure.mechanism_code`) · 방법 그림(MET · 시술 케이스 `case_method`) 1 장 이상. 원천 `PROCEDURE-HUB/assets/procedure-images/`(판 2026-11-17-native-svg-v1 · 의료 검수 전) → 캡션에 「개념도 · Procedure Hub · 의료 검수 전」. 허브 그림이 없는 항(1-0 · 6-5 · 11-1 · 13-2-4)은 codex 가 새로 그림. 우리가 그린 그림은 그대로 둠 | 사용자 「원리 그림 · 시술 방법 그림은 필요」 · 허브 연결 원리 64/69 · 방법 65/69(코디 대조) |
| 2026-12-03 | ⑥ 효과 칸 하위 줄 이름 「나타나는 때」 → **「효과 시기」**(나머지 「지속」 · 「다시 받는 주기」 그대로). docx 샘플 확인 끝 — 전체를 docx + PDF 하나로 | 사용자 「효과 시기라고 하자 나머지는 괜찮아 · 전체 하나의 doc pdf로」 |
| 2026-12-03 | **그림 정리(v0.2)**: 코디가 132 장 렌더 전수 판정(`figure-verdict.md`) — 뺌 8(겹침) · 다시 그림 16(허브 스타일 · 허브 SVG 견본) · 남김 108. 같은 장 안 같은 허브 그림은 처음 한 번만, 다음 항은 「그림 ○ 참고」. 「그림 근거:」 줄은 원고에 두고 docx 인쇄본에서 뺌 | 사용자 「검수 제대로 안 할래?」 · 판정표 「응 그렇게 해」 |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| writer(SPEC-001) | `term_c60997ae-e891-47f3-b25a-8b0fc6dbae8a` | `task_53e9bb20baca` | `ctx_347a98701027` | `textbook-v1-write-brief.md` | 완료 — SPEC 확정(codex 3 회차 PASS) |
| builder | `term_8f38afe9-4cc9-410e-9aee-825ca558711c` | `task_4d3dfa745303` | `ctx_cf4257a5b04a` | `textbook-v1-build-brief.md` | 완료 — check.py C01~C25 · build.py · 시험 57 |
| reviewer_doc(codex) | `term_108bf73d-0b0a-4327-8a55-0b09bb746ee7` | — | — | review-doc r1~r3 | 완료 |
| author 00 | `term_3e6be56b-0eca-49ad-84bc-4c51ca6f0837` | `task_f5808aadcf1e` | `ctx_11da0f6595f8` | `textbook-v1-author-00-brief.md` | 상태는 §1 |
| author 01 | `term_1c259e60-1362-4192-88c9-ce7facbc9822` | `task_890abe23ef5c` | `ctx_22a32984a5d8` | `textbook-v1-author-01-brief.md` | 상태는 §1 |
| author 02 | `term_9cd70658-562b-4014-bb99-1d79d571d347` | `task_788fd07bf2f6` | `ctx_f0f93375f81e` | `textbook-v1-author-02-brief.md` | 상태는 §1 |
| author 03 | `term_fe54f441-fd18-4c3a-a8dd-a7dfb129798e` | `task_2c73e78adc89` | `ctx_3fd092f69a50` | `textbook-v1-author-03-brief.md` | 상태는 §1 |
| author 04 | `term_c519db71-a486-446e-bd67-0dd69af01a17` | `task_3bd8334a7377` | `ctx_ab45b0d5e2fe` | `textbook-v1-author-04-brief.md` | 상태는 §1 |
| author 05 | `term_cc81698a-8aef-40cd-bade-2ef761da7b07` | `task_9f0f8244f349` | `ctx_247f4a99ad71` | `textbook-v1-author-05-brief.md` | 상태는 §1 |
| author 06 | `term_a9b83abc-3139-48e7-8ba6-e1d1c9c3938a` | `task_f54a26fe53ae` | `ctx_59df0a6bd31f` | `textbook-v1-author-06-brief.md` | 상태는 §1 |
| author 07 | `term_b6c8ad2e-7063-44da-9fd3-7b9a2ebe608d` | `task_4e2a42cc348b` | `ctx_891fdcb4fa11` | `textbook-v1-author-07-brief.md` | 상태는 §1 |
| author 08 | `term_cd4303cc-f0dc-4a8b-9a50-bc1235ba629e` | `task_dd879fb5d5ee` | `ctx_043769ab33b8` | `textbook-v1-author-08-brief.md` | 상태는 §1 |
| author 09 | `term_4949afee-e25c-4827-b905-7bc26ca365c9` | `task_2a65ddec6ec3` | `ctx_50145964bfa8` | `textbook-v1-author-09-brief.md` | 상태는 §1 |
| author 10 | `term_e696ac6c-d152-433d-9a3f-dfc746dbb26d` | `task_e2182e568a67` | `ctx_45c26708d8a1` | `textbook-v1-author-10-brief.md` | 상태는 §1 |
| author 11 | `term_47332e79-10d1-484e-aedb-cac7c6ef87dd` | `task_7df342a50627` | `ctx_e7a902555ad9` | `textbook-v1-author-11-brief.md` | 상태는 §1 |
| author 12 | `term_b9698e12-c443-475b-88bf-d7dd4234e7d8` | `task_ebc2943dffd9` | `ctx_61cbc9decd3a` | `textbook-v1-author-12-brief.md` | 상태는 §1 |
| author 13 | `term_337a1dc4-a68b-40b5-8412-53659822e6aa` | `task_edf4d6a3fc26` | `ctx_1741b6e0a1dc` | `textbook-v1-author-13-brief.md` | 상태는 §1 |
| author 14 | `term_72e7c0af-fd41-47c3-9c31-b1a0aa89e644` | `task_a22093757ac5` | `ctx_fe3c4179a106` | `textbook-v1-author-14-brief.md` | 상태는 §1 |
| author ap | `term_70fd67a1-f87f-4614-8d41-33dcb8b3415b` | `task_cba021fb827a` | `ctx_a82b75aca2bd` | `textbook-v1-author-ap-brief.md` | 상태는 §1 |
| illust-00-04 | `term_fd3888a6-923b-4dbe-9714-b1510282aed1` | `task_e5d223aa949e` | `ctx_cdd6b1e99459` | `textbook-v1-illust-00-04-brief.md` | 상태는 §1 |
| illust-01 | `term_a689e3d3-0059-47b0-962a-e6b673077120` | `task_63505f2199b8` | `ctx_cfe40f12ae50` | `textbook-v1-illust-01-brief.md` | 상태는 §1 |
| illust-02 | `term_bd77b1bb-2254-4e5b-9c9a-27f831cc1bae` | `task_582da730eda1` | `ctx_cfe81ea1c54d` | `textbook-v1-illust-02-brief.md` | 상태는 §1 |
| review-ch-00 | `term_57367c75-be10-4ed8-8aee-0b820e57d7b2` | `task_bd8ad9dee829` | `ctx_ec03da2731f1` | `textbook-v1-review-ch-00-brief.md` | 상태는 §1 |
| review-ch-01 | `term_a1f3193d-973e-4254-9ac0-ca0c2ed4f56c` | `task_fe5b569dbba3` | `ctx_4717cfdc2828` | `textbook-v1-review-ch-01-brief.md` | 상태는 §1 |
| review-ch-03 | `term_c25f8a39-98a2-4fab-a795-c9fc2c0acb7f` | `task_8cb85d4d2048` | `ctx_cab1f5a77ffc` | `textbook-v1-review-ch-03-brief.md` | 상태는 §1 |
| review-ch-04 | `term_f006cfa7-3796-4c85-9362-e1a733d3283f` | `task_6324d38ff69f` | `ctx_31485df16dc7` | `textbook-v1-review-ch-04-brief.md` | 상태는 §1 |
| review-ch-02 | `term_bd77b1bb-2254-4e5b-9c9a-27f831cc1bae` | `task_7f3a812e9af8` | `ctx_5b4e22eb94aa` | `textbook-v1-review-ch-02-brief.md` | 상태는 §1 |
| illust-05-06 | `term_fd3888a6-923b-4dbe-9714-b1510282aed1` | `task_f38e67d7ae7d` | `ctx_3427cac26741` | `textbook-v1-illust-05-06-brief.md` | 상태는 §1 |
| review-ch-05 | `term_a689e3d3-0059-47b0-962a-e6b673077120` | `task_15f66b5922ac` | `ctx_64eeeb47ac56` | `textbook-v1-review-ch-05-brief.md` | 상태는 §1 |
| review-ch-06 | `term_5acf12b8-7ffb-4a6d-bbea-b2612eef7924` | `task_1cd29a7fc16a` | `ctx_b993d2356164` | `textbook-v1-review-ch-06-brief.md` | 상태는 §1 |
| fix-04 | `term_c519db71-a486-446e-bd67-0dd69af01a17` | `task_71750cf09fcc` | `ctx_c4fe78e0f922` | `textbook-v1-fix-04-r1-brief.md` | 상태는 §1 |

run: `run_78f465e9da38`

## 4. 산출물

- 목차: `baseline-toc.md`
- 교과서 레포: https://github.com/kknaksss/skin-textbook (private)

## 5. 이력 (최신이 위)

- `2026-12-03` 작업 시작. 명동점 상담 표준 흐름(artifact FAzaCpCtFYUE7ribAS72tW #final) 확인 → 상담 보조 도구는 보류, 교과서 먼저. 목차 · 결정 확정 · 비공개 레포 생성
