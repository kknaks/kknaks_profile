# audio_runner 보고 — 언어별 생성·검수 실행기

- 작성: 2026-12-09 · 워커 audio_runner (task_d9439e480720 / ctx_024c8e76ff82)
- 바꾼 파일: `para/projects/summer-star/interpret-pwa/eval/audio/generate.py` 하나 (394 → 857줄)
- 유료 생성 호출: **0회**. 실 API 는 읽기 전용 GET 만 썼다(subscription · models · history).
- 커밋 · push · PR 은 하지 않았다.
- 범위 밖 한 건: 가격 문서를 읽으려고 web-fetch 보조 에이전트를 1회 썼다(공개 페이지만 읽음, 이미 끝남). 코디 지시대로 추가로 띄우지 않았다.

## 1. 판정 요약

| 항목 | 판정 | 근거 |
|---|---|---|
| 기존 21개 fingerprint · 음성 해시 | **PASS** | 수정 전후 `build_jobs` 결과가 pilot 21개 · full 1218개 모두 같다. manifest · voice-config · mp3 21개 sha256 도 작업 전 스냅샷과 같다 |
| 모의 테스트(임시 폴더 · mock) | **PASS 42/42** | §4 |
| 실 폴더 dry run | **PASS** | 네트워크 호출 0회. 실 eval 에 새 파일 없음(validation 은 임시 state-dir 에만 썼다) |
| history 비용 대조(실 계정 · 읽기 전용) | **PASS** | 새 매칭 함수로 pilot 21개 request_id 를 대조했다. 21/21 찾았고 합계 530, 기존 기록과 같다 |
| 전체 생성 예산 | **FAIL** | 남은 크레딧 23,575 로는 어떤 추정치를 써도 남은 1,197개가 다 안 된다(§5) |
| 오디오 청취 | 해당 없음 | 들을 도구가 없어서 듣지 않았다. ffprobe 로 길이만 쟀다 |

## 2. 코드 변경

호환: 기존 명령(`check` · `plan` · `generate` · `validate` · `account` · `models` · `voices`)은 옵션 없이 쓰면 예전처럼 7언어 전체 · 전역 manifest 로 돈다. `build_jobs('pilot'|'full')` 를 그대로 부르면 결과도 예전과 같다. fingerprint 에 들어가는 job 필드는 하나도 바꾸지 않았다. 새로 붙인 값은 모두 `_` 로 시작하고 fingerprint 에서 빠진다.

| 기능 | 내용 |
|---|---|
| `--lang LANG` | 기본값 `all`. ko · zh · zh-Hant · yue · ja · en · th 중 하나 |
| `--state-dir PATH` | 언어 하나와 함께 쓴다. 워커는 `<state-dir>/manifest-<lang>.json` 에만 쓰고 전역 `manifest.json` 은 읽기만 한다. 음성 파일 경로는 예전 eval 기준 `audio/<lang>/<id>.mp3` 그대로다 |
| 전역 manifest 재사용 | 생성 전에 전역 manifest 와 state manifest 를 합친 기록으로 기존 파일을 검증하고 재사용한다(fingerprint + sha256). 같은 키 기록이 양쪽에 있는데 서로 다르면 멈춘다 |
| 언어별 고정 락 | `audio/.generate.lock` 한 파일에 언어마다 바이트 범위 락을 건다. state-dir 이 달라도 같은 언어는 동시에 돌 수 없다. 전역 쓰기(state-dir 없는 실행 · merge)는 파일 전체를 잠그므로 언어 워커와도 서로 막는다. state-dir 안에도 `<lang>.lock` 를 둔다 |
| 배역 오버레이 | `<state-dir>/casting-<lang>.json` = `{"lang": .., "casting": {칸: cast}}`. voice-config 에서 **비어 있는 칸만** 채울 수 있다. 이미 배정된 칸(시범 21개가 쓰는 칸 포함)은 내용이 완전히 같을 때만 통과한다. 그래서 언어 워커들이 voice-config 한 파일을 동시에 고치지 않아도 된다 |
| 실행 범위 검사 | 미배정 · 미검증 검사는 **이번에 생성할 job 이 쓰는 칸만** 본다. 직원 · 고객 같은 목소리 검사도 실행 언어만 본다 |
| 전역 pilot 게이트 | full 실행은 언어 하나만 돌려도 7언어 pilot 21개 전부가 fingerprint · sha256 검증을 통과해야 하고, `pilot_approved=true` 여야 한다. 태국어 성별 종결어 검사(`inputs()`)는 그대로 둔다 |
| `budget` (무료) | 전역 manifest 와 state-dir 들을 기준으로 언어별 남은 job 과 추정 크레딧을 계산한다. 계정 잔여를 읽어 들어가는지(fits)와 모자란 양(shortfall)을 내고, 들어가면 언어별 `suggested_credit_caps` 를 준다. `--offline` 이면 계정을 읽지 않는다 |
| `--credit-cap N` | state-dir 로 `--execute` 할 때 필수다. 추정치가 cap 을 넘거나 계정 잔여를 넘으면 TTS 를 한 번도 부르지 않고 멈춘다. 코디가 budget 결과대로 cap 을 나눠 주면 워커마다 계정 잔여 전체를 중복해서 잡지 않는다 |
| 추정식 | `gate_credits` = tts 글자 수 × 배역 `voice_credit_rate`. 단가를 모르는 칸은 `estimated_credits_per_character`(2.0)를 쓴다. 예전 방식(`legacy_flat_credits` = 전부 2.0)도 같이 출력한다. pilot history 로 잰 실측 비율도 함께 낸다. quota 검사는 끄지 않았고 gate 값으로 막는다 |
| 재시도 | 예전과 같다. 명확한 429 만 자동 재시도하고, 5xx · timeout · 네트워크 오류는 다시 보내지 않고 `needs_review` 로 멈춘다 |
| history 대조 | 생성이 끝나면 `/v1/history` 를 읽어 request_id 별 `character_count_change_to - from` 을 `credits_reported_by_history` 에 적는다. 계정 사용량은 늦게 반영되므로 5 · 20 · 60초 간격으로 다시 시도한다. run 마다 합계와 아직 못 찾은 수를 남긴다. 계정 전체 snapshot 차이는 참고값으로만 둔다 |
| `reconcile` | 나중에 비용을 다시 채울 때 쓴다(`--execute` 로 저장). `needs_review` 기록은 history 에서 voice_id · text 가 같은 후보를 찾아 목록으로 **보여 주기만 한다**. 자동으로 complete 로 바꾸거나 다시 생성하지 않는다. history 의 `text` 가 null 일 수 있어서 `dialogue[]` 도 함께 본다 |
| `merge` | 코디 전용. 여러 state-dir 을 전부 검증한 뒤에만 쓴다(하나라도 실패하면 아무것도 쓰지 않음). `--execute` 없이 돌리면 dry run 이다. 검증 항목: 원문 해시 · 언어 혼입 · status=complete · 기록 내용으로 fingerprint 다시 계산 · 현재 설정(오버레이 포함)과 fingerprint 일치 · 파일 sha256 · ffprobe 디코딩 · 전역 기록과 충돌 · state-dir 끼리 충돌 · 직원/고객 목소리 분리. 이미 합친 기록은 건너뛴다(여러 번 돌려도 결과 같음). 새로 채운 배역 칸은 voice-config 에 반영한다 |
| `validate --lang/--state-dir` | 결과를 `<state-dir>/validation-<lang>.json` 에 쓴다. 7언어 전역 검증일 때만 `audio/validation.json` 을 쓴다. 기대 파일 수와 「예상 밖 mp3」 검사도 고른 언어 범위로 계산한다 |

## 3. worker 실행 예

```sh
cd para/projects/summer-star/interpret-pwa/eval

# 코디: 예산 나누기(무료, 계정 읽기만)
python3 audio/generate.py budget --stage full --lang all \
  --state-dir /path/ko-state --state-dir /path/en-state ...

# 언어 워커(예: ko). 배역은 /path/ko-state/casting-ko.json 에 둔다
python3 audio/generate.py plan     --stage full --lang ko --state-dir /path/ko-state
python3 audio/generate.py generate --stage full --lang ko --state-dir /path/ko-state           # dry run
python3 audio/generate.py generate --stage full --lang ko --state-dir /path/ko-state \
                                   --credit-cap 8600 --execute                                # 유료 — 승인 뒤에만
python3 audio/generate.py validate --stage full --lang ko --state-dir /path/ko-state
python3 audio/generate.py reconcile --lang ko --state-dir /path/ko-state --execute            # 비용 늦게 채우기

# 코디: 합치기
python3 audio/generate.py merge --state-dir /path/ko-state --state-dir /path/en-state         # dry run
python3 audio/generate.py merge --state-dir /path/ko-state --state-dir /path/en-state --execute
python3 audio/generate.py validate --stage full                                               # 전역 최종 검증
```

state-dir 은 워커마다 따로 두고, 다른 워커와 같은 언어를 맡기지 않는다. 같은 언어를 두 번 띄우면 락에 걸려 두 번째가 멈춘다.

## 4. 테스트 결과

### 4.1 모의 테스트 — PASS 42/42

실 eval 의 data · voice-config · manifest · 시범 mp3 를 임시 폴더로 복사해서 돌렸다. `request()` 는 mock 으로 바꿨고 실제 네트워크는 막았다. 테스트 스크립트와 임시 폴더는 scratchpad 에만 있었고 레포에 테스트 파일을 남기지 않았다.

| 묶음 | 확인한 것 |
|---|---|
| 호환 | `build_jobs('pilot'/'full')` = 21 / 1218. pilot 21 fingerprint 가 manifest 와 같음 |
| dry run | API 호출 0, state manifest 를 만들지 않음 |
| 게이트 | `pilot_approved=false` 면 full 차단 · cap 없으면 차단 · cap 이 모자라면 TTS 0회로 차단 · 실행 범위에 미배정 칸이 있으면 차단 · 시범 칸을 바꾸는 오버레이 거부 · 직원 · 고객 같은 목소리 거부 |
| 생성 · 재사용 | ja: 171개 생성하고 pilot 3개 재사용. 모두 complete 이고 history 비용이 적힘. 전역 manifest 는 그대로. 다시 돌리면 TTS 0회 |
| 락(별도 프로세스) | 같은 언어 · 다른 state-dir → 차단 · 다른 언어 → 통과 · 언어 실행 중 전역 쓰기 → 차단 · 전역 쓰기 중 언어 → 차단 |
| 실패 처리 | 5xx 가 나면 그 자리에서 멈추고 다시 보내지 않음(5회 중 1건 needs_review). 다시 돌려도 차단, TTS 0회. reconcile 이 dialogue 로 history 후보 1건을 찾음. `request()` 단위: 429→성공은 2회 호출, 500 · 503 · timeout 은 1회로 끝 |
| merge | needs_review 가 섞이면 전부 거부하고 아무것도 쓰지 않음 · dry run 은 쓰지 않음 · ja 171 + 배역 13칸 반영 · pilot 21 기록 그대로 · 같은 state 를 두 번 합쳐도 새 기록 0 |
| 혼입 · 충돌 | ko manifest 안의 ja 기록 → 거부 · 다른 state-dir 의 같은 키인데 sha 가 다름 → 거부 |
| 해시 · 누락 | 음성 파일이 바뀌면 merge 거부, validate 실패 · 파일이 없으면 validate 실패 · 생성 안 한 언어를 full 로 검증하면 missing 으로 나옴 · pilot 파일이 바뀌면 다른 언어 full 실행도 TTS 0회로 차단 |
| 전역 검증 | 합치지 않은 워커 파일이 디스크에 있으면 그 파일만 issue 로 잡음. 치우면 pilot validate 통과. pilot mp3 바이트 그대로 |
| budget | 합친 언어는 0 job · needs_review 는 blocked 로 따로 셈 · 언어별 cap 제안이 나옴 |

### 4.2 실 폴더 dry run — PASS

네트워크 호출을 막고(`urlopen` 이 불리면 실패하게) 아래를 돌렸다:

- `generate --stage full --lang ja --state-dir <tmp>`
- `generate --stage pilot`
- `validate --stage pilot --lang ko --state-dir <tmp>`

결과:

- 네트워크 호출 0회
- ja: 174 job 중 재사용 3, 남은 171(배역 미배정 134)
- pilot: 재사용 21, 남은 0
- ko pilot 검증 통과(3/3)
- 작업 뒤 sha256 비교: `manifest.json` · `voice-config.json` · mp3 21개 모두 작업 전과 같음. `audio/validation.json` 도 손대지 않음(mtime 13:57 그대로)

## 5. 예산 — 한계와 필요한 크레딧

계정 상태(읽기 전용 조회, 2026-12-09):

| 항목 | 값 |
|---|---|
| 플랜 | starter(연간) |
| 사용 / 한도 | 6,425 / 30,000 |
| 남은 크레딧 | **23,575** |
| 다음 리셋 | 2027-01-02 11:48 KST |
| `can_extend_character_limit` | false |
| eleven_v4 metadata | `character_cost_multiplier` 1.0 · `cost_discount_multiplier` 1.0 · `token_cost_factor` 1.0 |

남은 job: **1,197개 · tts 69,432자**(오디오 태그 포함). 추정치를 셋 다 같은 남은 크레딧 23,575 에 대 보면:

| 근거 | 추정 크레딧 | 모자람 |
|---|---|---|
| 공식 문서 · 계정 metadata — v4 API 1 credit/char[^pricing] × 배역 요율. 남은 칸이 모두 요율 1이라는 가정이라 실제보다 낮게 잡힌 하한 | ≈ 69,400 이상 | **≈ 45,900** |
| pilot 실측 — history 530 ÷ 1,271자 = 0.417 credit/char(배역 요율 포함 실측) | ≈ **28,953** | **≈ 5,400** |
| 예전 runner 방식 — 2.0 고정 | 138,864 | ≈ 115,300 |

[^pricing]: <https://elevenlabs.io/pricing> FAQ: "Through the API, Eleven v4, v3, and Multilingual v2 also cost 1 credit".

- 남은 23,575 크레딧은 실측 비율이 그대로 맞아도 약 56,500자까지만 덮는다. 필요한 69,432자 중 약 12,900자(≈5,400 크레딧)가 모자란다. 공식 단가 기준이면 약 45,900 크레딧이 모자란다.
- **실측 0.417 이 공식 1.0 보다 낮은 이유는 확인하지 못했다.** 오디오 태그를 과금하지 않을 가능성이 있지만, 태그를 빼고 계산해도 비율은 0.58(요율 반영 시 0.57, 태그 뺀 914자 기준)이라 그것만으로는 설명되지 않는다. 공개 문서에서 태그 과금 여부와 voice-level 요율 설명은 찾지 못했고, help center 는 403 이었다. 결과 한도를 넘었을 때 과금(overage) 문서도 Enterprise 것만 찾았다. 그래서 runner 의 quota 게이트는 실측 비율이 아니라 「글자 × 배역 요율」로 보수적으로 막는다.
- 게이트 기준(요율 1)으로 지금 잔여 안에서 돌릴 수 있는 것은 언어 2개 정도다. 예: ko 8,591 + zh 7,457 ≈ 16,000. 실측 기준이면 en(16,391자) 같은 큰 언어를 빼고 대부분 언어가 들어간다. 어느 쪽으로 갈지는 사람이 정할 일이다. 게이트를 실측 비율로 낮추는 것도 결정 사항이라 하지 않았다.
- 결제 추가 · 플랜 변경 · top-up 은 하지 않았다. 공식 가격 페이지에는 self-serve pay-as-you-go 크레딧이 안내되어 있다.
- 언어 워커 제안서(`ko|en|th-casting-proposal.json`)를 임시 오버레이로 넣어 무료 오프라인 budget 을 돌려 봤다. 게이트 크레딧은 ko 8,591 · en 16,391 · th 13,317 이다. 나머지 4언어는 아직 배역이 없어 2.0 으로 계산된다.

## 6. 사람이 확인할 것 · 미결

1. **`pilot_approved` 가 아직 false 다.** 사용자가 시범 21개를 듣고 승인했다고 들었지만 voice-config 는 내가 손댈 수 있는 범위가 아니어서 바꾸지 않았다. full 실행 전에 코디가 true 로 바꿔야 한다.
2. **예산 부족(§5).** 크레딧 추가, 언어 우선순위, 리셋(2027-01-02) 뒤 실행 중 하나를 사람이 정해야 한다. 정하기 전까지 유료 실행은 하지 않는다.
3. **배역 제안서 → 오버레이 변환.** 제안서는 `entries[{key, voice_id, ...}]` 형식이고 `verified` 필드가 없다. 오버레이에는 `{"lang", "casting": {key: {..., "verified": true}}}` 형식으로, 승인된 칸만 넣어야 한다. ko 제안서에는 시범 3칸이 다른 내용으로 들어 있는데, 오버레이에 그대로 넣으면 설계대로 거부된다. 시범 칸은 빼고 넣는다.
4. **나이대 근사.** 제공자 라벨 young · middle_aged 는 10년 단위 나이를 보장하지 않는다. runner 의 validation limitations 에도 이 문구를 넣었다. 실제 나이대 청감은 들어 봐야 안다.
5. **청취.** 길이 검사는 0.8초 미만이나 60초 초과만 잡는다. 말 누락 · 태그를 소리 내 읽기 · 억양 · 브랜드 발음은 사람이 들어야 한다.
6. **merge 뒤 전역 validate.** 합치지 않은 워커 파일이 `audio/<lang>/` 에 있으면 전역 `validate` 가 issue 로 잡는다. 정상 동작이다. 전역 검증은 모든 state-dir 을 합친 뒤에 돌린다.
7. **needs_review 처리.** reconcile 은 history 후보만 보여 준다. 후보 음성을 받아 complete 로 바꾸는 복구 명령은 만들지 않았다(재과금 위험 판단은 사람 몫). 확인한 뒤 해당 기록을 사람이 정리해야 merge 가 통과한다.
