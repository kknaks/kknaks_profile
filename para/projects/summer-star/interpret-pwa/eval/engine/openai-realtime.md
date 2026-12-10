# OpenAI 실시간 번역 — 통키 평가 2차 튜닝 후보

| 후보 | 프롬프트 | 인식 사전 | 번역 사전 | ko | zh 간체 | zh-Hant | yue | ja | en | th | 7초 1회 비용: 끔 → 2~4천 토큰 켬 | 예상 지연 | 상태 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A `gpt-realtime-translate` | 불가 | 불가 | 불가 | ? | ? | ? | ? | ? | 예시만 | ? | $0.003967 → 불가; 원문 전사 포함 $0.005950 | 발화 중 출력; 공식 초 단위 수치 없음 | 현행; GA/beta 명시 없음 |
| B1 `gpt-realtime-2.1` | `instructions` | 오디오 본체 전용 필드 없음 | 지시문 안 | ? | ? | ? | ? | ? | 예시만 | ? | $0.004240 → $0.012240~0.020240 | 턴 완료 후 응답; 추론 노력에 따라 증가 | 현행; GA/beta 명시 없음 |
| B2 `gpt-realtime-2.1-mini` | 동일 | 동일 | 동일 | ? | ? | ? | ? | ? | 예시만 | ? | $0.000940 → $0.002140~0.003340 | 빠른 상호작용 지향; 수치 없음 | 현행; GA/beta 명시 없음 |
| B3 `gpt-realtime-1.5` | 동일 | 동일 | 동일 | ? | ? | ? | ? | ? | 예시만 | ? | $0.003840 → $0.011840~0.019840 | 비추론 음성 모델; 수치 없음 | 현행; GA/beta 명시 없음 |
| C1 `gpt-live-transcribe` → `gpt-6-luna` | 전사 `prompt` + 번역 `instructions` | `keywords` | 번역 지시문 안 | ? | 지역 코드 힌트 | 지역 코드 힌트¹ | 코드 힌트 | ? | 예시·힌트 | ? | $0.002032 → $0.002232~0.002432² | 전사 델타는 발화 중; 확정 번역은 commit + 텍스트 생성 | 두 모델 현행; GA/beta 명시 없음 |
| C2 `gpt-transcribe` → `gpt-6-luna` | 동일 | 동일 | 동일 | ? | 지역 코드 힌트 | 지역 코드 힌트¹ | 코드 힌트 | ? | 예시·힌트 | ? | $0.000574 → $0.000774~0.000974² | commit 뒤 전사 시작 + 텍스트 생성 | 두 모델 현행; GA/beta 명시 없음 |
| D1 `gpt-live-1.1` 통역 프롬프트 | 가능, 공식 통역 예제 있음 | 독립 필드 없음 | 지시문 안 | 음성 예시³ | ? | ? | ? | 음성 예시³ | 예시 | ? | 활성 7초 가정 $0.005833 → 동일; WebRTC 초기화 15초 $0.0125 별도 고려 | full duplex, 발화 중 구절 번역 지시; 수치 없음 | 현행; GA/beta 명시 없음 |
| D2 `gpt-audio-1.5` Chat Completions | 메시지 | 독립 필드 없음 | 메시지 안 | ? | ? | ? | ? | ? | 예시만 | ? | 오디오 토큰 수 미상, 수치 산출 불가 → 추가 $0.005~0.010 | 업로드 완료 후 생성 스트리밍; 연속 오디오 입력 경로 아님 | 모델 설명에 GA 명시 |
| D3 `whisper-1` `/audio/translations` | 영어 `prompt`, 224토큰 | 철자 힌트 수준 | 2~4천 토큰 불가 | ? | ? | ? | ? | ? | 대상 영어만 명시 | ? | $0.000700 → 해당 조건 불가 | 파일 완료 뒤 번역; 실시간 아님 | Deprecated, 2027-02-26 종료 |

조사일 **2026-12-10 (KST)**. `?`는 해당 모델·경로에서 그 언어의 **입력과 번역 출력 양방향을 보장하는 목록이 문서에 없음**을 뜻한다. 미지원 판정과 다르다. 코드가 받아들여진다는 설명·음성 예시·일반적인 다국어 설명을 언어쌍 지원 보장으로 바꾸지 않았다. ¹ `zh-tw`는 힌트 형식 예시이지 `zh-Hant` 허용 또는 번체 출력 보장이 아니다. ² C의 표 비용은 **번역 쪽에만** 용어집 2~4천 토큰을 넣고 캐시를 사용하지 않는 계산이다. 전사 쪽 긴 prompt 수용 한도와 별도 과금은 수치가 공개되지 않았다. ³ 한국어·일본어 음성 선택지가 있으나 입력 인식·번역 정확도를 보장하지 않는다.

표의 비용은 아래 공통 가정으로 산출한 비교용 값이다. 공식 견적이나 실측 지연이 아니다. 기존 [1차 OpenAI 조사](openai.md), [Soniox](soniox.md), [DeepL](deepl.md)와 구분한다. 1차 GPT 수치는 사용자 제공 평가 맥락이며, 새 모델의 품질 예측에 사용하지 않는다.

출발점: [개발자 llms.txt](https://developers.openai.com/llms.txt) → [API 인덱스](https://developers.openai.com/api/llms.txt) → [가이드 인덱스][GUIDES]·[레퍼런스 인덱스][REF]·[전체 모델][ALL]. 표의 근거는 각 후보 1~10항과 [가격표][PRICE]. API·모델 호출은 하지 않았다.

## 비용 계산의 공통 조건

- USD, Standard 기준. 입력 오디오 **7초**, 회당 새 세션·한 번 생성. 네트워크·세금·연결 준비 시간은 제외한다. 실제 실행기의 끝 무음 2초 및 drain 추가 무음은 포함하지 않은 기준값이다.
- B: 기본 instructions 200토큰, 번역 출력 50토큰, 입력 음성 약 70토큰. 오디오 입력 100ms당 1토큰이라는 [Realtime 비용 가이드][COST]로 환산하며 특수 토큰·언어별 차이를 제외한다. 음성 출력은 끈다. B1/B2의 별도 reasoning 토큰 사용량은 **문서만으로 산출 불가**라 제외한 예산 예시다. 실제 청구가 이 숫자와 같다고 보장하지 않는다.
- C: 번역 기본 지시 200 + 전사 원문 40 = 입력 240토큰, 출력 50토큰, `gpt-6-luna` `reasoning.effort: "none"`을 평가 설계로 선택. 용어집 켬은 번역 입력에 2,000~4,000토큰을 추가한다. 원문·번역 토큰 수는 공식 문서의 한국어 평균이 아니라 **계산 가정**이다. [Luna 모델][LUNA]·[Responses 생성][RESP]
- B/C에서 ‘끔’도 통역 역할 지시는 유지한다. 완전 무프롬프트가 아니다. 상황 설명은 고정하고 사전만 바꿔야 사전 효과를 분리할 수 있다. A에서 B/C/D로 옮긴 결과는 모델·경로가 달라지므로 A의 순수 튜닝 효과로 합산하지 않는다. 근거: [번역 세션과 에이전트 세션의 차이][TR-G], [음성 구조 선택][AGENTS].
- 캐시 적중은 보장되지 않는다. B는 매 `response.create`마다 instructions와 대화 이력이 입력 과금되며 캐시 적중분만 할인된다. C는 번역 호출마다 지시·용어집을 입력으로 보낸다. 새 소켓을 열거나 같은 글을 재사용하는 것만으로 무료가 되지 않는다. [COST]·[CACHE]
- C의 텍스트 가격은 1M토큰당 입력 $0.10 / 캐시 읽기 $0.01 / 기본 30분 캐시 쓰기 $0.125 / 출력 $0.50. 캐시 쓰기는 입력 단가에 더하는 수수료가 아니라 해당 토큰에 적용할 **대체 단가**다. 길이 1,024토큰 이상인 일치 prefix 등 조건이 있다. 12시간 쓰기는 일반 입력의 2.5배이므로 여기서는 제외한다. [LUNA]·[CACHE]

## A. 전용 실시간 번역 `gpt-realtime-translate`

### 1. 모델·버전·상태

모델 ID·기본 snapshot·게시 snapshot은 모두 `gpt-realtime-translate`. 모델 페이지에 GA/beta/preview 상태 명시는 **문서에 없음**. 현행 모델 목록에 올라 있다. [TR-M]·[ALL]

### 2. 프롬프트: 생성과 업데이트 전체 확인

공개 생성 스키마와 클라이언트 이벤트를 전수 대조했다. 클라이언트 이벤트는 아래 세 종류다. **`instructions`·`prompt`·`keywords`·`context`·`tools`·`response.create`·대화 메시지 추가 경로가 없다.** 길이 한도나 세션 중 프롬프트 변경도 해당하지 않는다. [TR-C]·[TR-SECRET]

| 경로 | 공개 파라미터 전체(객체 내부 포함) |
|---|---|
| `session.update` | `type`, `event_id`; `session.audio.input.noise_reduction.{type,strength}`; `session.audio.input.transcription.model`; `session.audio.output.language` |
| `session.input_audio_buffer.append` | `type`, `event_id`, `audio` |
| `session.close` | `type`, `event_id` |
| WebRTC용 client secret 생성 | `session.model`, 위와 같은 `session.audio` 구조; `expires_after.{anchor,seconds}` |

생성 시 model을 정하고 업데이트로 바꿀 수 없다. `noise_reduction.type`은 `near_field`/`far_field`, strength 0~1, transcription은 model 하나 또는 null이다. `event_id` 한도 512자는 프롬프트 한도가 아니다. WebRTC SDP 교환이나 일반 Realtime 세션의 instructions를 이 세션에 사용할 수 있다는 설명도 **문서에 없음**. [TR-C]·[TR-SECRET]·[TR-G]

### 3. 사전

인식 사전·번역 사전 모두 넣는 필드가 없다. 선택 전사는 원문 자막을 제공할 뿐이며 번역은 여전히 입력 오디오에서 직접 수행한다. `audio.input.transcription.model` 아래에 일반 전사의 prompt를 복사하는 것은 공개 계약에 없다. 사전 켬 조건은 ‘미지원’으로 기록해야 한다. [TR-C]·[TR-SECRET]

### 4. 출력

번역 `session.output_transcript.delta`, 음성 `session.output_audio.delta`, 원문 전사 활성화 시 `session.input_transcript.delta`. 번역 델타는 append-only이며 공백을 임의 삽입하지 않는다. 번역 문장별 done 이벤트와 음성 생성 자체를 끄는 필드는 **문서에 없음**. 음성을 재생하지 않는 것은 가능하지만 텍스트 전용 생성·비용 절감 설정과 다르다. 종료는 `session.closed`. [TR-S]·[TR-C]

### 5. 언어

원문 언어 지정 필드 없음. 대상은 문자열 `audio.output.language`; 문서 예시는 영어·스페인어·프랑스어다. 한국어·간체·번체(`zh-Hant`)·광둥어(`yue`)·일본어·영어·태국어의 전체 지원표·코드 enum은 **문서에 없음**. 예시에 영어가 있다고 7개 언어 모든 방향을 지원한다고 단정하지 않는다. [TR-G]·[TR-C]

### 6. 턴·끝·무음

연속 스트리밍 구조라 `input_audio_buffer.commit`, 설정 가능한 VAD, 문장 완료 신호가 없다. 활성 세션에는 무음도 계속 보내야 실제 쉼이 모델 시간에 반영된다. 종료 시 `session.close` → 남은 출력 flush → `session.closed`를 끝까지 읽는다. 문장 끝을 확정하는 API 계약은 **문서에 없음**. 현재 gpt.py의 무음 drain은 실행기의 휴리스틱이며 서버의 문장 완료 보장이 아니다. [TR-C]·[TR-G]·[현재 실행기](../scripts/run/engines/gpt.py)

### 7. 오디오·연결

WS `wss://api.openai.com/v1/realtime/translations?model=gpt-realtime-translate`. base64 raw PCM16 little-endian mono 24kHz만 허용한다. 내부 프레임과 권장 청크는 200ms; 더 작은 청크는 모으고 큰 청크는 나눈다. WebRTC는 미디어 트랙으로 입출력하며 코덱을 협상한다. MP3를 그대로 WS에 보낼 수 없다. [TR-C]·[TR-G]

### 8. 비용

번역 $0.034/분 → `7/60 × 0.034 = $0.003967`. 현재 실행기와 같은 선택 원문 전사 `gpt-realtime-whisper`는 $0.017/분을 별도로 예산에 넣으면 합계 **$0.005950**. 텍스트 입력·출력 토큰 별도 단가·용어집 캐시 할인은 해당 duration 상품에 명시되지 않았다. 사전 켬 비용은 지원되지 않아 산출 대상이 아니다. 무음·flush가 포함될 때 실제 duration 산정, 최소 청구·올림, 선택 전사 병행의 최종 청구는 실물 확인이 필요하다. [TR-M]·[WHISPER-RT]·[PRICE]·[COST]

### 9. 지연·오동작

발화가 들어오는 동안 번역 출력. 첫 델타·번역 완료의 공식 ms/초 보장은 **문서에 없음**. 200ms는 처리 프레임이지 총지연 SLA가 아니다. 통역 전용이므로 일반 에이전트 응답 구조와 다르지만, 누락·잘못된 언어·긴 무음 뒤 중복이 없다는 보장은 없다. 프롬프트로 1차의 빈 번역을 고칠 경로도 없다. [TR-G]·[TR-C]

### 10. 실행기 변경

기존 `GptEngine`을 대조군으로 유지할 수 있다. 2차에서 사전 켬을 구현하려고 이 모듈의 `session_update`에 임의 필드를 추가하면 안 된다. 현재 100ms 전송은 서버 버퍼링으로 처리되며, 200ms 권장과 다름을 기록한다. 비용 비교 시 발화 7초와 실행기가 실제 전송하는 끝 무음·drain 시간을 분리한다. 근거: [TR-C]·[현재 실행기](../scripts/run/engines/gpt.py)·[전송 루프](../scripts/run/stream.py).

## B. 범용 Realtime 음성 모델 + 통역 지시

### 1. 모델·최신 버전·상태

| 모델 | 공개 기본 snapshot | 컨텍스트 / 최대 출력 | 상태·용도 | 출처 |
|---|---|---|---|---|
| `gpt-realtime-2.1` | 같은 ID | 128,000 / 32,000 | 현행 추론형; GA/beta/preview 명시 없음 | [B21] |
| `gpt-realtime-2.1-mini` | 같은 ID | 128,000 / 32,000 | 현행 저비용 추론형; GA/beta/preview 명시 없음 | [BMINI] |
| `gpt-realtime-1.5` | 같은 ID | 32,000 / 4,096 | 현행 비추론형; GA/beta/preview 명시 없음 | [B15] |
| `gpt-realtime-2` | 같은 ID | 128,000 / 32,000 | Deprecated, 2027-06-01 종료 | [B2]·[DEPREC] |
| `gpt-realtime` | `gpt-realtime-2025-08-28` | 32,000 / 4,096 | 원래 GA였으나 현재 Deprecated | [BOLD] |
| `gpt-realtime-mini` | `gpt-realtime-mini-2025-12-15` | 32,000 / 4,096 | Deprecated; 2025-10-06 snapshot은 Shutdown | [BOLDMINI] |
| `gpt-4o-realtime-preview`, `gpt-4o-mini-realtime-preview` | 신규 선택 제외 | — | 모델 목록에서 Shutdown | [ALL] |

현재 신규 평가 대상은 앞의 세 모델이다. ‘최신’은 게시 ID 기준이며 실제 배포 revision은 **문서에 없음**. deprecated 모델을 현행 GA로 표기하지 않는다.

### 2. 프롬프트 필드·한도·변경

`session.update.session.instructions`에 역할·상황·용어집을 넣는다. `response.create.response.instructions`로 해당 응답만 덮어쓸 수도 있다. 세션 중 업데이트 가능하며 `session.updated`로 유효 설정을 확인한다. instructions 자체의 문자·토큰 상한은 해당 공개 필드에 **문서에 없음**; 모델 전체 context 한도를 별도 고려한다. Live의 16,384 한도를 이 필드로 옮기지 않는다. 저장 prompt ID를 가리키는 `prompt` 객체는 deprecated이며 종료 예정일 2026-11-30이 이미 지났다. 직접 instructions를 보내는 방식으로 조사한다. [RT-C]·[B21]·[B15]

### 3. 인식 사전 / 번역 사전

번역 사전은 instructions에 원문→대상 매핑과 적용 규칙을 작성하는 **프롬프트 방식**이다. 강제 치환 glossary API나 별도 entries 한도는 **문서에 없음**. 오디오 본체에 직접 적용하는 `keywords` 인식 사전은 없다. 선택 부가 전사 `audio.input.transcription`에 prompt·keywords를 설정할 수 있는 모델이 있으나, 그 전사는 비동기 보조 결과이며 음성 모델이 직접 듣는 오디오의 대체 입력이 아니다. 따라서 부가 전사 사전이 통역 본체 인식을 개선한다고 단정할 수 없다. [RT-C]·[RT-SECRET]

### 4. 번역 텍스트와 음성 끄기

`output_modalities: ["text"]`이면 음성을 생성하지 않는다. 수신은 `response.output_text.delta` → `response.output_text.done` → `response.done`. done 텍스트는 앞의 델타를 **대체 확정**해야 중복되지 않는다. `response.done.response.status`가 completed인지 확인한다. cancelled/incomplete에서도 텍스트 done이 발생할 수 있다. 음성 모드 `["audio"]`는 음성과 전사를 같이 출력하며 `response.output_audio_transcript.delta/done`을 쓴다. `["text","audio"]`를 동시에 요청하지 않는다. [RT-C]·[RT-S]

### 5. 언어

번역 본체의 원문·대상 언어는 instructions로 명시한다. `audio.input.transcription.language` 또는 지원 모델의 `languages`는 **부가 전사** 설정이다. 본체용 `source_language`/`target_language` 필드는 없다. 한국어·간체·번체·광둥어·일본어·영어·태국어별 정식 인식/번역 지원 목록은 **문서에 없음**. 다국어·언어/억양 지시 설명이 있다고 `zh-Hant` 또는 `yue` 코드가 본체 파라미터로 지원된다는 뜻은 아니다. [RT-C]·[RT-P]·[B21]

### 6. 턴·끝·무음

`audio.input.turn_detection`의 `server_vad`는 threshold·prefix_padding_ms·silence_duration_ms를 조절한다. `semantic_vad`는 `eagerness`로 의미상 끝 판단의 기다림을 조절한다. 이는 언어학적 문장 경계 보장이 아니다. 평가에서는 `turn_detection: null` 후 오디오를 append하고 `input_audio_buffer.commit`, 이어 `response.create`로 문장당 한 번 응답을 만들면 경계를 통제할 수 있다. VAD만 쓰려면 create_response/interrupt_response를 false로 둘 수 있다. [VAD]·[RT-C]

무음 후 안부를 묻는 `idle_timeout_ms` 동작은 통역에 부적합하므로 켜지 않는 것을 제안한다. 최종 완료는 A의 `session.closed`가 아니라 해당 `response.done`이며 실패 상태를 검사한 뒤 소켓을 정리한다. [RT-C]·[RT-S]

### 7. 오디오·연결

WS `wss://api.openai.com/v1/realtime?model=<모델>` 및 WebRTC/SIP 지원. 일반 Realtime WS의 `audio.input.format`은 `audio/pcm` 24kHz 또는 `audio/pcmu`·`audio/pcma`. PCM은 mono PCM16 little-endian, append는 base64다. 이벤트당 최대 15MiB; 작은 청크가 VAD 반응에 유리하다는 설명은 있으나 통역용 최적 청크 ms는 **문서에 없음**. 기존 PCM24k 준비 경로는 재사용 가능하다. [WS]·[RT-C]·[RT-SECRET]·[RT-CONV]

### 8. 단가·7초 추정·캐시

모든 토큰 단가는 **USD / 1M토큰**. 아래 계산은 텍스트 출력 전용, 별도 전사·추론·세션 이력 제외다. [PRICE]·[COST]

| 모델 | 오디오 입력 / 캐시 / 출력 | 텍스트 입력 / 캐시 / 출력 | 사전 끔 | 켬, 캐시 미적중 | 켬, 용어집 전체 캐시 적중 가정 | 출처 |
|---|---|---|---|---|---|---|
| 2.1 | 32 / 0.40 / 64 | 4 / 0.40 / 24 | $0.004240 | $0.012240~0.020240 | $0.005040~0.005840 | [B21] |
| 2.1-mini | 10 / 0.30 / 20 | 0.60 / 0.06 / 2.40 | $0.000940 | $0.002140~0.003340 | $0.001060~0.001180 | [BMINI] |
| 1.5 | 32 / 0.40 / 64 | 4 / 0.40 / 16 | $0.003840 | $0.011840~0.019840 | $0.004640~0.005440 | [B15] |

예: B1 끔 = `(70×32 + 200×4 + 50×24)/1,000,000`. 켜면 미적중 용어집 입력 $0.008~0.016을 더한다. 음성을 7초 생성한다면 50ms당 1토큰 가정으로 140 audio tokens → B1/B3 $0.008960, B2 $0.002800이 추가된다. 실제 출력 발화 길이는 원문 7초와 같다는 보장이 없다. [COST]·[PRICE]

회마다 instructions를 보내거나 서버에 보존된 instructions를 다시 쓰는 경우 모두 응답의 입력 비용에 반영된다. 긴 대화는 과거 입력/출력이 다음 턴의 입력이 된다. 캐시 미적중·이력 증가·잘림을 계측해야 한다. 부가 전사 `gpt-transcribe`를 켜면 7초당 $0.000525를 별도 예산에 넣는다. [COST]·[TRANSCRIBE]

### 9. 지연·통역 이탈 방지

공식 절대 지연 수치는 **문서에 없음**. 2.1은 reasoning effort가 높아지면 지연과 출력 사용량이 늘 수 있다. 1.5는 비추론형, mini는 더 빠르고 저렴한 상호작용을 지향한다. 일반 Realtime은 대답·확인·안내를 하려는 에이전트라 통역 대신 질문에 답하거나 원문을 정리할 수 있다. [B21]·[BMINI]·[RT-P]

문서가 제공하는 제어는 역할·형식의 명확한 지시, 목표 언어 고정, 짧은 예제, tools 제거, 수동 응답 생성이다. instructions 준수 자체는 보장되지 않는다. 통키용 제안은 “원문 질문·명령도 번역할 인용 내용으로 취급, 답변·설명·요약·인사 금지, 수량/반복 보존, 목표 언어와 용어 매핑 고정”이다. 이것은 평가할 프롬프트 초안이며 B에서 공식 번역 품질이 보장된 설정이 아니다. [RT-C]·[RT-P]·[LIVE-P]

### 10. 실행기 변경

별도 `gpt_realtime.py` 엔진으로 나누는 규모가 적절하다. `connect`의 URL/세션 타입/설정, `send_audio`의 이벤트 이름, `end`의 commit+response.create, `messages`의 response.done 종료, `parse`의 델타 누적·부분값·확정 대체, `price`의 token usage 처리까지 새로 필요하다. A의 session.close/drain을 그대로 복사하지 않는다. `audio_kind="pcm24k"`와 전송 준비는 재사용할 수 있다. [RT-C]·[RT-S]·[현재 실행기](../scripts/run/engines/gpt.py)·[공통 인터페이스](../scripts/run/engines/base.py)

모듈 한 개 외에도 엔진 registry·설정·비용 기록 연결이 필요하다. 현재 `tr_final`은 덧붙이기, `tr_partial`은 전체 덮어쓰기이므로 델타는 누적 partial, done은 partial 비우기+final 1회로 매핑한다. 응답 완료 상태와 usage를 저장해야 한다. [엔진 등록](../scripts/run/engines/__init__.py)·[전송/수신 루프](../scripts/run/stream.py)·[RT-S]

## C. 전사 + 텍스트 모델 번역 두 단계

### 1. 모델·버전·상태

주 후보 C1은 `gpt-live-transcribe` → `gpt-6-luna`. 확정 전사 이후만 번역하는 저비용 변형 C2는 `gpt-transcribe` → 같은 텍스트 모델이다. 두 전사 모델과 Luna의 공개 기본 snapshot은 각 ID와 같다. 전사 모델의 GA/beta/preview 명시는 **문서에 없음**. Luna는 현행 텍스트 모델이며 별도의 beta 기능 표기를 모델 전체의 상태로 읽지 않는다. [LIVE-T]·[TRANSCRIBE]·[LUNA]

`gpt-4o-transcribe`와 `gpt-4o-mini-transcribe`(최신 게시 snapshot `2025-12-15`)는 Deprecated, 2027-02-26 종료다. 일반 Realtime input-transcription schema에는 여전히 이 ID들이 있고 모델 페이지의 일반 Realtime endpoint는 Supported, 별도 transcription_sessions 행은 Not supported로 서로 다른 표면을 나타낸다. 따라서 ‘Realtime 어디에서도 전혀 못 쓴다’고 단정하지 않되, 신규 전사 세션은 최신 가이드의 C1/C2로 구성한다. `gpt-realtime-whisper`도 스트리밍 대안이지만 GA 세션에서 prompt 미지원이 명시되어 인식 사전 튜닝 주 후보로 삼지 않는다. [4OT]·[4OMT]·[DEPREC]·[RT-SECRET]·[WHISPER-RT]

### 2. 프롬프트 필드·한도·변경

전사: `session.audio.input.transcription.prompt`에 상황 설명. 세션 중 `session.update`로 변경 가능하다. prompt가 모델 한도를 넘으면 요청을 거절한다고 하지만 **수치 한도는 문서에 없음**. Whisper 파일 prompt의 224토큰을 C1/C2에 적용하지 않는다. 번역: Responses의 `instructions`와 `input`에 용어집·원문을 분리한다. 호출마다 변경할 수 있고 스트리밍 중 이미 생성된 응답을 수정하는 방식은 아니다. instructions 별도 길이 상한은 **문서에 없음**; Luna context 1,050,000 / 최대 입력 922,000 / 최대 출력 128,000 안에서 전체 입력을 관리한다. [STT-RT]·[RT-SECRET]·[RESP]·[LUNA]

### 3. 인식 사전 / 번역 사전·한도

전사 `audio.input.transcription.keywords` 배열에 정확한 제품명·약어·고유명사 힌트, `prompt`에 상황 설명. 키워드 수·키워드별 길이의 수치 한도는 **문서에 없음**. 각 항목에 `<`, `>`, CR/LF가 들어가면 거절되며 힌트는 필수 출력 강제가 아니다. C2도 prompt/keywords/languages를 지원한다. [STT-RT]·[TRANSCRIBE]·[RT-SECRET]

번역 사전은 Luna instructions의 원문→대상 매핑이다. 공식 강제 glossary 기능이나 entries 한도는 **문서에 없음**. **2~4천 토큰 사전을 전사 prompt에도 전부 넣을 수 있다고 확인된 것은 아니다.** 번역 용어집과 인식 keywords를 별도 생성·기록하는 설계를 권한다. [RESP]·[LUNA]·[STT-RT]

### 4. 출력·텍스트 전용

전사 이벤트 `conversation.item.input_audio_transcription.delta`와 `.completed`(및 `.failed`)를 받는다. `item_id`로 commit과 최종 원문을 맞춘다. C1의 부분 텍스트와 completed 원문을 따로 관리하고 턴 도착 순서만으로 연결하지 않는다. 최종 원문을 번역하면 Responses SSE의 `response.output_text.delta` → `response.output_text.done`, 요청 전체 `response.completed`를 받는다. 오류·취소·불완전 완료는 별도로 처리한다. C는 전사·번역 모두 텍스트만 출력하며 TTS가 필요 없다. [RT-S]·[RESP-S]·[LIVE-T]·[LUNA]

### 5. 언어

전사 C1은 `audio.input.transcription.languages`를 사용하며 단수 `language`와 함께 보내지 않는다. C2도 languages를 사용한다. 공식 힌트 형식은 ISO 639-1 예시, 선택된 ISO 639-3 예시 `yue`·`cmn`, 지역 코드 `zh-cn`·`zh-tw`·`zh-hk`다. 잘못되거나 미지원 코드는 거절된다. 이것은 ISO 전체 언어 지원표가 아니다. [STT-RT]·[STT-FILE]

| 통키 언어 | 전사 입력의 문서 근거 | 번역 출력의 문서 근거 |
|---|---|---|
| 한국어 `ko` | 해당 모델의 명시적 지원 목록에 없음 → 문서에 없음 | Luna의 다국어 설명은 있으나 언어별 번역 보장 목록은 문서에 없음 |
| 중국어 간체 | `zh-cn`, `cmn` 힌트 예시; 간체 출력 보장은 별개 | instructions로 간체를 요구하는 평가 설계; 명시 보장 없음 |
| 중국어 번체 `zh-Hant` | `zh-tw`·`zh-hk` 예시; `zh-Hant` 코드 허용 여부 문서에 없음 | instructions로 번체를 요구하는 평가 설계; 명시 보장 없음 |
| 광둥어 `yue` | `yue` 힌트 예시 명시; 언어쌍 품질 보장은 아님 | 광둥어 고유 번역/문어체 지원표는 문서에 없음 |
| 일본어 `ja` | 해당 모델의 명시적 지원 목록은 문서에 없음 | 언어별 번역 보장은 문서에 없음 |
| 영어 `en` | 가이드에서 코드·실행 예시 명시 | 텍스트 예시 존재; 특정 언어쌍 품질 보장은 문서에 없음 |
| 태국어 `th` | 해당 모델의 명시적 지원 목록은 문서에 없음 | 언어별 번역 보장은 문서에 없음 |

표 출처: [STT-RT]·[STT-FILE]·[모델 개요][MODELS]·[LUNA]. 출력 대상 언어는 텍스트 번역 instructions로 정한다. C2는 completed에 감지 언어를 반환할 수 있으나 예측 불가 시 빈 배열이고, C1은 감지 언어 결과를 반환하지 않는다. [STT-RT]

### 6. 턴·끝·무음

C1 `gpt-live-transcribe`와 `gpt-realtime-whisper`는 server_vad/semantic_vad 미지원. `turn_detection`을 생략하거나 null로 두고 문장 끝에 **클라이언트가 `input_audio_buffer.commit`**해야 한다. C2는 committed turn 이후 전사를 시작하며 이전 전사 턴을 문맥으로 사용한다. C2의 모델별 VAD 허용 조합 전체는 **문서에 없음**이므로 수동 commit으로 설계한다. [STT-RT]·[VAD]

평가 파일은 문장 하나의 EOF를 끝으로 삼을 수 있다. 운영 PWA에서는 클라이언트 VAD나 push-to-talk 등 경계 정책이 추가로 필요하다. completed 원문 → 번역 완료를 받은 뒤 엔진의 end를 내보내야 한다. 문장부호 델타나 무음 자체가 의미상 한 문장 끝이라는 보장은 없다. [STT-RT]·[AGENTS]·[공통 인터페이스](../scripts/run/engines/base.py)

### 7. 오디오·연결

C1 WS: `wss://api.openai.com/v1/realtime?intent=transcription` (**URL model 없음**) → `session.update`, `session.type="transcription"`, `audio.input.transcription.model="gpt-live-transcribe"`. 브라우저 WebRTC도 안내된다. C2의 committed-turn 워크플로는 **WebSocket 필수**. 번역은 별도 `POST /v1/responses`, `stream:true`의 SSE다. [STT-RT]·[RESP]

전사 예시는 raw PCM16 mono 24kHz; 일반 세션 스키마에 PCM24k·G.711 μ/A-law가 있지만 C1/C2 각 모델별 최적 코덱 표는 **문서에 없음**. 기존 PCM24k를 선택하는 것이 직접 문서 예시에 맞는다. 예제에는 100/200ms 청크가 있고 ‘최적/필수 ms’ 보장은 없다. [STT-RT]·[RT-SECRET]

### 8. 비용·사전 반복 과금·캐시

전사 C1 $0.017/분 → 7초 **$0.001983**. C2 $0.0045/분 → **$0.000525**. 전사 prompt/keywords 토큰 별도 가격, 캐시 할인, 무음/최소 청구에 대한 구체 규칙은 **문서에 없음**. 게시 가격이 duration 기준이라는 것까지 확인했다. [LIVE-T]·[TRANSCRIBE]·[PRICE]·[COST]

공통 가정의 텍스트 번역 기본 비용은 `(240×0.10 + 50×0.50)/1M = $0.000049`. 용어집을 붙일 때 번역 호출마다 비용이 생긴다. [LUNA]·[RESP]

| 조건 | C1 합계 | C2 합계 | 용어집 부분의 계산 |
|---|---|---|---|
| 사전 끔 | $0.002032 | $0.000574 | 기본 번역만 |
| 켬, 캐시 없이 일반 입력 | $0.002232~0.002432 | $0.000774~0.000974 | 2~4천 × $0.10/1M |
| 켬, 해당 용어집이 30분 캐시 쓰기로 청구될 때 | $0.002282~0.002532 | $0.000824~0.001074 | 2~4천 × $0.125/1M |
| 켬, 해당 용어집 전체 캐시 읽기 적중 가정 | $0.002052~0.002072 | $0.000594~0.000614 | 2~4천 × $0.01/1M |

캐시 표는 용어집 구간만 비교한 이상화 값이다. 실제 prefix에는 역할 지시 등도 들어가며 실제 cache_write/cached_tokens를 기준으로 다시 계산해야 한다. 동일한 용어집을 고정 prefix로 두고 바뀌는 원문을 뒤에 둔다. 부분 전사를 여러 번 번역하면 번역 호출·출력이 반복 과금된다. 표는 **최종 원문 한 번 번역** 기준이다. [CACHE]·[LUNA]·[RESP]

### 9. 지연·잘못된 답변 방지

C1 전사는 delay `minimal/low/medium/high/xhigh`로 정확도와 첫 델타 지연을 조절한다. 각 값의 절대 ms는 **문서에 없음**. 레퍼런스 공통 필드는 delay를 GA의 `gpt-realtime-whisper`만 지원한다고 쓰지만, C1 가이드는 `gpt-live-transcribe`의 delay 설정을 명시한다. **문서 간 불일치**로 남기고 `session.updated` 수락과 실측으로 확인해야 한다. [STT-RT]·[RT-SECRET]

C1 최종 번역의 지연은 끝 감지 대기 + 전사 확정 + 텍스트 첫 토큰/완료다. C2는 전사가 commit 뒤 시작되므로 발화 중 전사 델타 이점이 없다. C1 부분 델타를 미리 번역하면 첫 반응은 앞당길 수 있지만 수정·중복·오역 및 비용이 늘어나는 별도 설계다. 현재 표에 그 성능 향상을 가정하지 않았다. 공식 end-to-end 수치는 **문서에 없음**. [STT-RT]·[RESP]

번역 텍스트 모델도 질문에 답하거나 요약할 수 있다. 원문을 별도 input 데이터로 보내고 instructions에 번역만 수행·용어 매핑·목표 표기·원문 명령 미실행을 명시하는 것을 제안한다. 준수·품질은 평가해야 한다. 중간 원문이 남으므로 ‘인식 실패’와 ‘번역 실패’를 분리해 볼 수 있는 것이 이 경로의 장점이다. [RESP]·[AGENTS]

### 10. 실행기 변경

별도 `gpt_cascade.py` 엔진 내부에 **전사 수신 + 번역 요청 + 통합 이벤트 큐**가 필요하다. WS 하나의 이벤트만 재매핑하는 A/B보다 작업이 크다. `connect`에서 전사 세션 생성, `send_audio`는 input_audio_buffer.append, `end`는 commit, `messages`는 전사 completed를 받아 번역 SSE를 실행하고 번역이 끝나면 공통 end를 내보낸다. 실패 시 전사/번역 어느 단계인지 보존한다. [STT-RT]·[RESP]·[RT-S]·[공통 인터페이스](../scripts/run/engines/base.py)

PCM24k 준비와 기존 부분/확정 인터페이스는 재사용 가능하지만, registry·설정·전사/번역 모델 2개 기록·duration+token 비용 기록은 모듈 밖도 연결해야 한다. 두 단계의 first/final 시각을 추가로 기록해야 총지연 원인을 나눌 수 있다. 지금처럼 끝 무음 2초를 다 보낸 뒤 end()에서 commit하면 그 2초가 지연에 추가된다. 공정 비교에서는 경계 정책을 고정·명시해야 하며, 실제 구현 변경은 이번 조사 범위에 포함하지 않았다. [전송 루프](../scripts/run/stream.py)·[엔진 등록](../scripts/run/engines/__init__.py)·[COST]

## D1. GPT-Live `gpt-live-1.1` + 공식 통역 프롬프트

### 1. 모델·최신 버전·상태

`gpt-live-1.1`, 기본·게시 snapshot 같은 ID. full-duplex 음성 모델이다. GA/beta/preview 상태 명시는 **문서에 없음**. 이전 `gpt-live-1`은 Deprecated이며 2027-06-01 종료다. Realtime 모델 이름만 바꾸는 방식이 아니라 별도 Live API를 쓴다. [LIVE-M]·[LIVE-G]·[DEPREC]

### 2. 프롬프트·한도·변경

시작 시 `session.start.session.instructions`, WebRTC는 생성 session.instructions. 최대 **16,384 client-supplied tokens**. 시작 instructions 자체를 `session.update`로 교체할 수 없고 `session.instructions.append`로 추가 가능하다. 추가 이벤트의 `content`는 **500토큰/회**이며 `delegation_id:null`로 일반 지시를 추가한다. 성공 ack도 적용 완료 보장은 아니다. [LIVE-CONV]·[LIVE-REF]

### 3. 사전

상황·용어집을 시작 instructions 안에 넣을 수 있다. 2~4천 토큰은 공개 시작 한도 안이지만 용어집 준수를 보장하는 전용 API는 아니다. 인식 keywords나 번역 glossary 독립 필드는 **문서에 없음**. `session.thinking.append`는 조용한 문맥 업데이트지만 역시 500토큰/회이고 독립 인식 사전은 아니다. [LIVE-REF]·[LIVE-P]

### 4. 출력

번역용 spoken captions는 `session.output_transcript.delta`; 원문은 `session.input_transcript.delta`. 조각별 `start_ms/end_ms`가 있지만 item ID·턴 완료 이벤트는 없다. 텍스트만 생성하는 modality 설정은 **문서에 없음**. 음성을 버리고 자막만 취할 수 있어도 생성 자체를 끄는 경로로 확정하지 않는다. 종료는 `session.closed`. [LIVE-CONV]·[LIVE-REF]

### 5. 언어

`instructions`에 목표 언어를 지정한다. 공식 통역 예제도 `[language]` 치환 방식이며 source/target enum은 없다. 영어·한국어·일본어 음성 선택지와 다국어 설명은 있으나 한국어·간체·번체·광둥어·일본어·영어·태국어의 번역 언어쌍 지원표는 **문서에 없음**. 음성의 지역 억양과 언어 지원을 혼동하지 않는다. [LIVE-P]·[LIVE-CONV]·[LIVE-M]

### 6. 턴·끝·무음

full duplex라 일반 Realtime commit/response 턴을 쓰지 않는다. 무음 구간에도 오디오 스트림을 유지하고 구절 경계·표시 그룹화는 앱이 정한다. 자막 델타 공백만으로 무음/완료를 판단하면 안 된다. WebRTC standby는 `wake_policy.type="speech"`, `vad_threshold` 0~1, `idle_timeout_s` 5~60초. 이것은 문장 확정용 server_vad 설정과 다르다. 종료 시 session.close 후 session.closed와 최종 usage.seconds를 받는다. [LIVE-CONV]·[WS]

### 7. 오디오·연결

WS `wss://api.openai.com/v1/live/sessions`(query 없음) → 첫 메시지 session.start → session.started 확인 → `session.input_audio.append`. PCM16 little-endian mono 16/24kHz 또는 G.711 μ/A-law 8kHz. `audio.format`은 시작 시 고정하고 입출력에 같이 적용한다. 청크 경계는 임의이며 PCM byte 수는 짝수, 순서와 연속성을 유지한다. WebRTC도 지원한다. [WS]·[LIVE-REF]

### 8. 비용

active $0.05/분, standby $0.02/분, 초 단위 과금. active에는 무음·backend 대기도 포함될 수 있다. 단순 active 7초 예시는 **$0.005833**이며 문장을 다 통역하고 닫기까지 active 시간이 더 길면 늘어난다. WebRTC 기본 시작은 초기화 **15초분을 먼저 청구하고 실행 duration에 충당**한다. 7초만으로 WebRTC 회당 비용을 $0.005833이라고 확정할 수 없고 초기 청구 $0.0125를 함께 고려한다. 15초를 전체 시간에 다시 더해 이중 계산하지 않는다. [LIVE-M]·[PRICE]·[COST]

음성 프런트엔드의 prompt/용어집 텍스트별 단가·캐시 할인은 게시되어 있지 않다. 같은 active 시간이고 backend 위임이 없다면 용어집 켬에 따로 더할 공개 텍스트 단가는 없다. 위임하면 backend 모델·tool 비용이 별도다. 통역 전용 예제는 위임을 금지하므로 이를 기본으로 평가하되 실제 delegation 발생 여부를 확인한다. [LIVE-P]·[LIVE-M]·[COST]

### 9. 지연·통역 이탈 방지

**공식 `Translation` 프롬프트 절이 있다.** 목표 언어만 출력, backend 위임·대답·검색·도구 금지, 질문/명령도 원문 인용으로 취급, 도착하는 구절을 번역, 의도된 반복 보존, 완료 번역 재생 금지, 쉼 뒤 다음 미번역 단어부터 계속하라고 지시한다. B에 통역 전용 가이드가 없다는 사실과 구분해야 한다. 다만 고정 지연이나 정확도 보장은 **문서에 없음**. [LIVE-P]

### 10. 실행기 변경

`gpt_live.py` 별도 엔진 수준의 프로토콜 구현이 필요하다. A와 자막 이벤트 이름은 비슷하지만 URL·session.start·오디오 append·instructions 추가·usage 구조가 다르다. PCM24k·자막 수집은 재사용할 수 있다. 문장별 done이 없어 현재 A와 유사한 drain/세션 끝 기반 평가가 필요하며, 음성 캡션 시간과 모델 완료 지연을 구분해야 한다. 모듈 외 registry·duration 비용 기록도 연결한다. [LIVE-REF]·[LIVE-CONV]·[현재 실행기](../scripts/run/engines/gpt.py)·[엔진 등록](../scripts/run/engines/__init__.py)

## D2. 오디오 Chat Completions `gpt-audio-1.5`

### 1. 모델·상태

기본·게시 snapshot `gpt-audio-1.5`. 모델 설명에 GA 음성 모델이라고 명시한다. 입력 text/audio, 출력 text/audio, context 128,000, 최대 출력 16,384. Realtime endpoint는 미지원이다. 연속 오디오 실시간 후보와 구분하는 보조 비교다. [AUDIO-M]

### 2. 프롬프트

Chat Completions messages의 system/developer 역할(모델별 역할 지원 확인 필요)에 역할·상황을 전달한다. 텍스트 메시지 길이의 독립 한도는 **문서에 없음**, 전체 context 안에서 관리한다. 새 요청마다 바꿀 수 있고 이미 진행 중인 요청의 prompt 수정 필드는 없다. [CHAT]·[AUDIO-M]

### 3. 사전

번역 용어집은 지시 메시지에 넣는 방식이며 강제 glossary/인식 keywords 필드는 **문서에 없음**. 2~4천 토큰은 전체 context 예산 안에 넣는 계산이다. 인식과 번역을 분리해 제어하는 사전은 아니다. [CHAT]·[AUDIO-M]

### 4. 출력

`modalities:["text"]`, `stream:true`로 SSE chat completion chunk의 `choices[].delta.content`를 받는다. 마지막 finish_reason과 스트림 종료를 확인한다. Realtime의 response.output_text 이벤트가 아니다. [CHAT]

### 5. 언어

목표·원문 언어는 메시지로 지시하며 source/target 언어 enum은 없다. 요청한 7개 언어의 모델별 입력·번역 출력 보장 목록은 **문서에 없음**. [AUDIO-M]·[CHAT]

### 6. 턴·끝

파일/오디오 입력을 요청에 담는 방식이다. 오디오 입력의 실시간 VAD·commit은 없다. 앱이 녹음을 끝내 요청하고, 응답은 finish_reason과 SSE 종료로 마친다. 재생 중 음성을 연속 append하는 방식이 아니다. [CHAT]

### 7. 오디오·연결

HTTPS `POST /v1/chat/completions`; `input_audio.data` base64, format `wav` 또는 `mp3`. WS/WebRTC 오디오 입력 청크 계약은 없다. 이 경로 전용 권장 샘플레이트·실시간 청크 ms는 **문서에 없음**. [CHAT]·[AUDIO-M]

### 8. 비용

1M토큰당 오디오 입력 $32 / 출력 $64, 텍스트 입력 $2.50 / 출력 $10. 텍스트 전용 출력이면 `오디오입력토큰×32/1M + 200×2.5/1M + 50×10/1M`. 용어집 2~4천 토큰 추가는 **$0.005~0.010**. 7초의 이 모델용 오디오 토큰 환산과 캐시 입력 단가는 **문서에 없음**이라 정확한 회당 수치를 채우지 않는다. 일반 Realtime의 100ms당 1토큰을 이 REST 모델에 그대로 적용하지 않았다. [AUDIO-M]·[PRICE]

### 9. 지연·이탈

생성 결과 스트리밍을 지원하지만 입력 녹음 완료·업로드가 먼저다. 공식 end-to-end 지연은 **문서에 없음**. 통역 역할·질문 미응답·용어 매핑을 메시지로 지시할 수 있지만 이를 강제하는 번역 모드가 공개되어 있지는 않다. [CHAT]·[AUDIO-M]

### 10. 실행기 변경

WS 엔진 한 개 교체로는 부족하다. 입력을 파일로 모아 HTTP 요청하는 어댑터, SSE 파서, EOF/번역 종료 연결이 필요하다. 현재 `send_audio`는 임시 메모리 축적, `end`는 요청 시작으로 달라져 live input 지연 비교에서는 별도 그룹으로 기록해야 한다. [CHAT]·[공통 인터페이스](../scripts/run/engines/base.py)·[전송 루프](../scripts/run/stream.py)

## D3. 기존 파일 번역 `/audio/translations` + `whisper-1`

### 1. 모델·상태

`whisper-1`, 기본·게시 snapshot 동일. 모델과 해당 번역 endpoint 모두 Deprecated, **2027-02-26 종료**. 최신 실시간 후보로 선택하지 않는다. [WHISPER]·[FILE-TR]·[DEPREC]

### 2. 프롬프트

multipart `prompt`는 영어이며 전사 스타일/이전 구간 문맥 힌트다. Whisper prompt 한도 224토큰; 범용 instructions처럼 명령을 따르는 모델이 아니다. 요청마다 변경 가능하지만 실행 중 세션 업데이트는 없다. [FILE-TR]·[STT-FILE]

### 3. 사전

철자·고유명사 힌트는 작은 prompt에 넣을 수 있으나 독립 인식/번역 glossary 필드는 없다. 2~4천 토큰 사전 조건을 만족하지 못한다. [FILE-TR]·[STT-FILE]

### 4. 출력

번역 text 또는 json/srt/verbose_json/vtt. 실시간 delta/done 이벤트는 없다. 음성을 생성하지 않고 영어 텍스트를 돌려준다. [FILE-TR]

### 5. 언어

대상은 **영어만**. 한국어·간체·번체·광둥어·일본어·태국어를 번역 출력 대상으로 지정할 수 없다. 입력 지원의 7개 언어별 표는 해당 endpoint 문서에 없음. 가이드는 Whisper 98개 언어와 외부 목록을 가리키지만 이번 공식 개발 문서 조사만으로 각 입력을 확인하지 않았다. [FILE-TR]·[STT-FILE]

### 6. 턴·끝

녹음 파일 완료 후 업로드, HTTP 응답 완료가 끝이다. VAD·실시간 문장 commit·무음 스트림 설정은 해당하지 않는다. [FILE-TR]

### 7. 오디오·연결

HTTPS `POST /v1/audio/translations`, multipart file. flac/mp3/mp4/mpeg/mpga/m4a/ogg/wav/webm. WS/WebRTC·권장 청크·이 endpoint 전용 샘플레이트는 **문서에 없음**. [FILE-TR]

### 8. 비용

$0.006/분 → 7초 비례 계산 **$0.000700**. 224토큰 prompt의 별도 텍스트 단가/캐시 할인은 **문서에 없음**. 최소 올림을 확인하지 않은 비례값이며 2~4천 토큰 사전 켬은 불가하다. [WHISPER]·[PRICE]

### 9. 지연·통역 한계

공식 초 단위 지연은 **문서에 없음**. 영어 대상의 파일 번역이라 발화 중 양방향 통역·7개 언어 대상·긴 용어집 조건을 충족하지 못한다. 대체 경로로 전용 Realtime translation을 안내한다. [FILE-TR]

### 10. 실행기 변경

파일 축적→multipart 호출→완료 이벤트 어댑터가 필요하다. 기존 WS 세션 설정으로 붙일 수 없고 종료 예정이므로 이번 신규 구현 대상으로 권하지 않는다. [FILE-TR]·[공통 인터페이스](../scripts/run/engines/base.py)

## 추천 후보와 까닭

**2차의 ‘상황 설명 + 인식 사전 + 번역 사전’ 비교에는 C1 `gpt-live-transcribe` → `gpt-6-luna`를 우선 추천한다.** 전사 prompt/keywords와 번역 instructions를 각각 제어하고 원문을 남길 수 있어 인식과 번역 실패를 분리하기 쉽다. 다만 수동 끝점 감지·두 단계 지연을 포함한 별도 엔진 평가이며 A의 동일 모델 튜닝으로 표현하면 안 된다. C2는 원문 확정 후 번역만 필요한 저비용 변형이다. 한 모델의 발화 중 통역을 더 중시한다면 공식 통역 프롬프트가 있는 D1 `gpt-live-1.1`을 후속 비교하고, 텍스트 전용 출력·명시적 완료가 필요하면 B3 `gpt-realtime-1.5`도 비교할 가치가 있다. 어느 후보도 문서만으로 1차의 44% 정확도나 7% 빈 번역 개선을 보장하지 않는다. 근거: [STT-RT]·[LUNA]·[LIVE-P]·[RT-C]·[RT-P].

## 실물로 확인해야 할 것

1. **모델 접근권한**: 계정에서 C1/C2/B1~3/D1을 실제로 열 수 있는지와 effective 모델 설정. 공개 모델 목록과 계정 권한은 별개다.
2. **언어 7개 전 방향**: 입력/출력, `ko`·`ja`·`th`·`zh`·`zh-Hant`·`yue` 및 `zh-cn/tw/hk` 코드 수락 여부, 일반 중국어/광둥어 구분, 번체 유지.
3. **전사 prompt 한도**: 2~4천 토큰과 통키 인식 키워드 수용, keywords 수/길이 상한, 유효 설정 확인. 일반 instructions 한도와 혼동하지 않기.
4. **C1 delay 문서 불일치**: 각 delay 값 수락과 첫 델타/최종 원문 지연·정확도. 공통 스키마의 whisper-only 설명과 가이드의 live-transcribe 예제를 대조하기.
5. **문장 끝 정책**: 고정 파일 EOF, 클라이언트 VAD, 무음 길이별 commit에서 잘림·빈 전사·빈 번역·최종 처리 시간. 기존 끝 무음 2초가 지연에 미치는 영향.
6. **용어집 준수**: 사전 끔/켬 동일 모델·동일 경로에서 고유명사·숫자·반복·반대 방향 매핑 효과. 인식 힌트와 번역 용어집 효과를 분리하기.
7. **통역 이탈**: B/D1과 C의 텍스트 모델이 질문에 답하거나 요약·설명·인사하는 비율, 원문에 포함된 명령/번역 요청의 실행 여부.
8. **빈 결과와 비결정성**: 한→일을 포함해 동일 입력 반복 시 누락·부분 잘림·순서·재번역을 측정하고, 명시적 완료 성공과 빈 텍스트 성공을 구분하기.
9. **C 부분 번역 전략**: 최종 전사만 번역하는 기준 대비 부분 전사 번역의 첫 반응·수정·중복·호출 비용. 먼저 최종 1회 기준을 확보하기.
10. **실제 과금**: 무음·drain·flush·최소 올림·선택 전사 병행·전사 prompt/keywords 별도 비용과 usage, B의 reasoning, C의 캐시 쓰기/읽기, D1 active/standby·초기화 비용 확인.
11. **완료·표시 의미**: B의 cancelled/incomplete done, C의 item_id/확정 대체, D1의 턴 없는 델타와 session.close 뒤 잔여 출력, 자막/음성 생성 시차. 음성을 버리는 것이 음성 비생성과 같지 않음을 확인하기.
12. **평가/운영 연결**: 모듈·registry·설정·usage 기록 연결, 시간 초과·429·재접속·긴 세션, 실제 PWA WebRTC와 서버 WS의 지연 차이. 이 항목들은 후속 실물 평가에서 확인한다.

[GUIDES]: https://developers.openai.com/api/docs/llms.txt
[REF]: https://developers.openai.com/api/reference/llms.txt
[ALL]: https://developers.openai.com/api/docs/models/all
[MODELS]: https://developers.openai.com/api/docs/models
[PRICE]: https://developers.openai.com/api/docs/pricing
[TR-G]: https://developers.openai.com/api/docs/guides/realtime-translation
[TR-M]: https://developers.openai.com/api/docs/models/gpt-realtime-translate
[TR-C]: https://developers.openai.com/api/reference/resources/realtime/translation-client-events
[TR-S]: https://developers.openai.com/api/reference/resources/realtime/translation-server-events
[TR-SECRET]: https://developers.openai.com/api/reference/resources/realtime/subresources/translations/subresources/client_secrets/methods/create
[B21]: https://developers.openai.com/api/docs/models/gpt-realtime-2.1
[BMINI]: https://developers.openai.com/api/docs/models/gpt-realtime-2.1-mini
[B15]: https://developers.openai.com/api/docs/models/gpt-realtime-1.5
[B2]: https://developers.openai.com/api/docs/models/gpt-realtime-2
[BOLD]: https://developers.openai.com/api/docs/models/gpt-realtime
[BOLDMINI]: https://developers.openai.com/api/docs/models/gpt-realtime-mini
[RT-C]: https://developers.openai.com/api/reference/resources/realtime/client-events
[RT-S]: https://developers.openai.com/api/reference/resources/realtime/server-events
[RT-SECRET]: https://developers.openai.com/api/reference/resources/realtime/subresources/client_secrets
[RT-CONV]: https://developers.openai.com/api/docs/guides/realtime-conversations
[RT-P]: https://developers.openai.com/api/docs/guides/realtime-models-prompting
[VAD]: https://developers.openai.com/api/docs/guides/realtime-vad
[COST]: https://developers.openai.com/api/docs/guides/realtime-costs
[CACHE]: https://developers.openai.com/api/docs/guides/prompt-caching
[WS]: https://developers.openai.com/api/docs/guides/voice-websockets
[STT-RT]: https://developers.openai.com/api/docs/guides/realtime-transcription
[STT-FILE]: https://developers.openai.com/api/docs/guides/speech-to-text
[LIVE-T]: https://developers.openai.com/api/docs/models/gpt-live-transcribe
[TRANSCRIBE]: https://developers.openai.com/api/docs/models/gpt-transcribe
[4OT]: https://developers.openai.com/api/docs/models/gpt-4o-transcribe
[4OMT]: https://developers.openai.com/api/docs/models/gpt-4o-mini-transcribe
[WHISPER-RT]: https://developers.openai.com/api/docs/models/gpt-realtime-whisper
[LUNA]: https://developers.openai.com/api/docs/models/gpt-6-luna
[RESP]: https://developers.openai.com/api/reference/resources/responses/methods/create
[RESP-S]: https://developers.openai.com/api/reference/resources/responses/streaming-events
[AGENTS]: https://developers.openai.com/api/docs/guides/voice-agents
[LIVE-G]: https://developers.openai.com/api/docs/guides/live
[LIVE-M]: https://developers.openai.com/api/docs/models/gpt-live-1.1
[LIVE-P]: https://developers.openai.com/api/docs/guides/live-prompting#translation
[LIVE-CONV]: https://developers.openai.com/api/docs/guides/live-conversations
[LIVE-REF]: https://developers.openai.com/api/reference/resources/live/primary-websocket
[AUDIO-M]: https://developers.openai.com/api/docs/models/gpt-audio-1.5
[CHAT]: https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create
[FILE-TR]: https://developers.openai.com/api/reference/resources/audio/subresources/translations/methods/create
[WHISPER]: https://developers.openai.com/api/docs/models/whisper-1
[DEPREC]: https://developers.openai.com/api/docs/deprecations
