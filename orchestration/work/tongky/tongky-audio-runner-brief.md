# [audio_runner] 언어별 생성·검수용 실행기 준비

너는 이번 작업의 맥락이 없다. 역할 문서는 `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/orchestration/roles/interpret-pwa/audio-runner/role.md` 한 개이며 다른 역할 파일은 없다.

## 1. SSOT — 먼저 읽을 것
- `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/audio/generate.py`
- `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/audio/voice-config.json`
- `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/audio/manifest.json`
- `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/data/` 의 확정 JSON 세 개 (읽기 전용)
기대는 개념: 해당 없음. 사용자가 시범 21개를 듣고 승인했고 언어별 워커 생성·검수를 요청했다.

## 2. 배경 / 무엇을 바꾸나
기존 실행기는 7언어 전체 생성만 지원하며 공통 manifest를 잠근다. 언어별 워커가 독립 결과를 만들고 코디가 합칠 수 있도록 개선한다. 시범 파일/요청 fingerprint는 절대로 바꾸지 않는다.

## 3. 계약
--lang LANG (기본 all), --state-dir PATH 지원. 외부 입력·오디오 경로는 기존 eval 기준 그대로이며 state-dir에는 언어별 manifest/lock을 기록한다. 전역 manifest는 읽어서 기존 21개를 검증·재사용한다. 각 워커의 전용 state-dir 결과를 코디가 안전하게 합칠 수 있는 merge 명령 또는 함수 제공. 서로 같은 언어를 중복 생성하지 못하게 언어별 고정 락이 필요하다.
유료 생성은 절대 하지 않는다. 코드와 모의 테스트만 실행하고 계정/모델/히스토리 read-only 조회는 허용한다. metadata의 young/middle-aged가 정확한 10년 나이대 보장이 아님을 유지한다.

## 4. 먼저 읽을 핵심 파일
위 generate.py 전체. python stdlib를 유지하고 ffprobe를 사용한다. 원문·번역·디렉션은 수정하지 않는다. API 키는 기존 load_env()로 환경변수에만 로드하며 내용은 절대로 출력하거나 다른 파일에 복사하지 않는다.

## 5. allowed_paths
- `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/audio/generate.py`
- `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/orchestration/work/tongky/audio-runner-report.md`
그 외 파일은 수정하지 않는다. data/raw/review/revised/check와 .env는 읽기만. 기존 음성·voice-config·manifest는 읽기만.

## 6. 구현 단계
1. 언어별 작업 선택/독립 상태/충돌 없는 통합을 구현한다. build_jobs('pilot'/'full') 기존 호출은 호환한다.
2. 전역 pilot 승인 게이트·fingerprint·SHA·태국어성별·직원고객목소리분리 검사를 보존한다.
3. 언어별 casting 중 실행 범위만 검사한다. 계정 전체 quota를 워커별로 중복 예약하지 않도록 실행 전 계산을 제공한다. 현재 단가 추정은 최대 voice rate 2를 모든 문자에 곱하므로 실제 비용과 차이가 큼; 공식문서/계정metadata 근거로 비용 산정 한계와 필요한 크레딧을 보고한다. quota 검사를 임의로 끄거나 대금 추가/플랜 변경하지 않는다.
4. 명확한 429만 자동재시도, timeout/5xx는 요청이력 대조 없이 중복과금하지 않는다. 요청별 history 비용 집계/지연 계정usage 처리 개선이 가능하면 구현한다.
5. 임시 디렉토리와 mock으로 재사용·누락·다른 언어혼입·중복통합·해시변경·기존21fingerprint 보존·API 호출 없는 dryrun을 검증한다. 테스트 파일은 새로 남기지 않는다.
6. 보고서에 코드 변경, 테스트 결과, worker 실행 예, 예산 한계, 아직 사람이 확인할 것을 적는다.

## 7. 범위 제약
유료 API 호출 0. 별도 번역/음성변경 0. 오디오를 직접 들을 도구 없이 청취 완료라고 쓰지 않는다. commit/push/PR 금지. 다른 워커를 발주하지 않는다. 코디는 이 worker가 실행기를 수정하는 동안 해당 파일을 수정하지 않는다.

## 8. 검증
모의 테스트와 dryrun 각1회, 기존21개 fingerprint와해시 불변. 결과 PASS/WARN/FAIL과 근거를 report에 남긴다. 사용자는 coordinator에게만 대화한다. 런타임 완료명령은 dispatch preamble을 우선하며 worker_done에 --outcome succeeded 또는 failed를 반드시 적는다. 완료 보고 뒤 idle.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_7aae2644-8f24-4ebc-a011-e0d3b243a9a1 --from term_aeae71d1-a382-4bff-8f98-d99dc74da30b \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "audio_runner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_7aae2644-8f24-4ebc-a011-e0d3b243a9a1 \
  --text "[worker_done] audio_runner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_7aae2644-8f24-4ebc-a011-e0d3b243a9a1 --text "[질문] audio_runner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
