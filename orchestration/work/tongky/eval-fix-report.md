# eval-fix 보고서 — 시범(pilot-1) 뒤 평가 스크립트 고침

작업 위치 `para/projects/summer-star/interpret-pwa/eval/scripts/`(아래 `scripts/`) · 2026-12-09 · 유료 API 호출 0회 · 키 출력 없음 · commit/push 안 함.
발주서 `eval-fix-brief.md` 3건을 고쳤다. 코디에게 물은 것은 없다. 설계에 없던 작은 선택 3개는 §4 에 적었다.

## 1. 고친 것

### 1-1. GPT 자막 빠짐 — 출력이 멈출 때까지 무음을 더 붙이고 닫는다 (사용자 결정 가)

| 파일 | 바꾼 것 |
|---|---|
| `config.json` | `engines.gpt.drain = {enabled: true, idle_sec: 1.5, max_sec: 15}` |
| `run/engines/base.py` | `drain_conf()`(설정에 drain 이 켜져 있으면 돌려줌) · `is_output(msg)`(기본 False) 추가 |
| `run/engines/gpt.py` | `is_output` = `session.output_audio.delta` · `session.output_transcript.delta`. 머리말에 고친 까닭을 적음 |
| `run/stream.py` | 끝 무음 2초를 보낸 뒤 엔진에 drain 설정이 있으면, 같은 0.1초 간격으로 무음 조각을 계속 보낸다. 마지막 출력에서 `idle_sec` 가 지나면 멈추고, 그래도 `max_sec` 에 닿으면 멈춘다. 그다음 `session.close` 를 보낸다. 출력을 받은 시각은 `_receive` 가 기록한다. 마감 시각(deadline)에 `max_sec` 를 더했다. raw 에 `{"ctl":"drain_done","extra_silence_ms","stop"}` 한 줄을 남긴다 |
| `run/record.py` | 기록 칸에 `extra_silence_ms` · `drain_stop`(idle · max) 추가. 더 보낸 무음은 `audio_sent_sec` 와 예상 비용(`estimated_cost.audio_min`)에 넣었다(§4-1) |

- 완료 시각(`last_final`)은 지금처럼 마지막 `output_transcript.delta` 를 받은 때다. 닫히는 시각은 `end_signal_sent` · `closed` 로 따로 남는다.
- `idle_sec` · `max_sec` 는 dry-run 의 `--time-scale` 에 맞춰 같이 줄어든다. 기록하는 무음 길이는 실제 소리 길이(조각 수 × 0.1초)다.
- Soniox · DeepL 은 설정에 drain 이 없어 동작이 그대로다.

### 1-2. 시술명 기계 채점 (`score/names.py`)

- **원문 자리 단위로 센다.** 한국어 원문(`ko-sentences.json` 의 `text`)에서 이름마다 표기가 나온 자리를 찾는다. 비교는 `name_key` 공간에서 하므로 띄어쓰기와 기호는 무시한다. 찾을 표기는 이름 · 괄호를 뺀 이름 · 괄호 안 · 이름과 키가 같은 forms 이다.
  어떤 이름의 자리가 전부 더 긴 다른 이름의 자리 안에 들어 있으면 「기준 없음(겹침 — 원문 자리가 X 안에 있음)」으로 개수에서 뺀다.
  - P-068 은 4개에서 2개가 됐다(엘라비에 리투오 · 엘라비에 리투오 파인). F-012 는 「보톡스」가 「턱보톡스」 안에 있어 3개에서 2개가 됐다. P-029 처럼 따로 나온 「다한증보톡스」는 센다.
  - 전체 174문장 중 겹침이 있는 문장은 32개다. 원문에서 자리를 못 찾은 이름은 전처럼 센다. 이런 이름이 4문장에 있다: P-058 · P-087 · P-115 · P-116(forms 가 원문 표기와 다름).
- **X→ko 에서 원문 표기도 맞음으로 친다.** 한국어 forms 와 함께 다음 표기도 인정한다.
  - decisions.json 의 영문 고정 표기(notation, 예: Elravie Re2O)
  - 원문 언어 X 의 허용 현지명(memo 의 「사용 가능」)
  - `check/names-by-lang.json` 표의 (이름, X) `accepted`. ko→X 는 지금 경로 그대로 쓴다.
- **덮은 이름이 별칭 규칙을 물려받는다(§4-2).** ko→X 에서는 덮인 짧은 이름의 「사용 안 함」 별칭도 덮은 이름 자리에서 틀림으로 본다. 예: 「Ellavié Rituo」에는 엘라비에의 금지 별칭 Ellavie 가 들어 있다. 그래서 엘라비에 리투오가 틀림이 된다. 이 규칙이 없으면 겹침 처리 때문에 고치기 전에 잡던 틀림이 빠짐으로 바뀐다.

### 1-3. 수치 정규화 (`score/normalize.py`)

pilot-1 scores.json 에서 수치가 「틀림」이나 「빠짐」인 칸 6개를 전부 다시 봤다.

| 칸 | 결과 | 판정 |
|---|---|---|
| en-ko F-012 deepl | 「50**개의 단위**」 | **정규화 빈틈** → 고침 |
| ko-th F-012 deepl | 「50 **หน่วย**」(태국어 「단위」) | **정규화 빈틈** → 고침 |
| ko-ja F-012 gpt | 「ジェオミンと国産から選べます。」(50 없음) | 실제 빠짐(1-1 의 자막 잘림 증상) |
| th-ko F-012 deepl | 「…주사 10회…」 | 실제 빠짐(50 없음) |
| yue-ko F-012 gpt | 「…50 가구…」 | 실제 틀림(단위를 잘못 옮김) |
| zh-Hant-ko F-012 gpt | 「…50이라면…」 | 실제 틀림(단위 없음) |

- 단위 표의 `unit` 에 `หน่วย` 를 더했다.
- 숫자와 단위 사이의 양사(`개의` · `개` · `个` · `個`)를 건너뛴다. 단, 단위가 바로 맞지 않을 때만 건너뛴다. 건너뛴 뒤에도 단위가 없으면 값만 읽는다(「50개」 → 50, 단위 없음).
  - 「개월」은 month 가 먼저 맞는다.
  - 한 글자 한글 단위 바로 뒤에 한글이 붙으면 단위로 보지 않는다. 「3개 장비」 · 「2개 주사」가 sheet · week 로 잘못 읽히지 않게 하려는 것이다.
- 정답 번역문 쪽 수치는 하나도 바뀌지 않았다. `ko-translations.json` 에서 `หน่วย` 또는 숫자+양사가 있는 10곳을 고치기 전과 같은 결과로 확인했다.

## 2. 시험

`.venv/bin/python -m pytest -q tests` → **53 passed**(기존 28 + 새 25).

| 파일 | 새 시험 |
|---|---|
| `test_engines_mock.py` | `test_gpt_drain_waits_for_late_transcript`: 로컬 가짜 서버가 오디오 델타를 먼저 0.3초 보내고, 0.1초 쉰 뒤 자막 델타를 늦게 보낸다. `session.close` 를 받으면 남은 것 없이 바로 닫는다. 자막 「Hello」를 다 받는지, `drain_stop=idle` 인지, 끝 무음 뒤 무음을 더 보냈는지, `extra_silence_ms` = 더 보낸 조각 × 10 ms 인지, `last_final < end_signal_sent` 인지 확인한다 · `test_gpt_without_drain_loses_late_transcript`: 같은 서버에서 drain 을 끄면 자막이 0개다(pilot-1 증상 재현) · `test_gpt_drain_stops_at_max`: 오디오가 끝없이 오면 상한에서 멈춤 · `test_gpt_drain_cost_includes_extra_silence`: 기록 칸 · 비용 반영. 기존 `test_gpt_flow` 는 drain 을 끈 채 프로토콜만 시험하도록 바꿨다 |
| `test_names.py` | 겹침 자리 세기(P-068 ko-en 2/2) · 따로 나온 짧은 이름은 셈(P-029) · X→ko 고정 표기 인정(P-068 en-ko) · X→ko 원문 언어 허용 현지명(P-019 zh-ko 맞음, ja-ko 는 아님) · X→ko 이름 표 accepted(표를 흉내 냄) · 덮은 이름의 별칭 물려받기(pilot-1 ko-en P-068 soniox) |
| `test_numbers.py` | 고친 꼴 8개 → (50, unit): `50개의 단위` · `50 개 단위` · `50개 유닛` · `50개유닛` · `50个单位` · `50個單位` · `50 หน่วย` · pilot-1 deepl 문장 · 넘치지 않는지 6개(`50개월` · `50개를 써요` · `3개 장비` · `2개 주사` · `2개 부위` · `50개`) · pilot-1 en-ko deepl 이 맞음이 되는지 |

그 밖에 dry-run 으로 가짜 GPT 를 끝까지 돌려 봤다(`--engines gpt --pairs ko-ja --sentences F-037,F-012 --time-scale 0.2`). 두 칸 모두 ok 이고, `extra_silence_ms` 1,400~1,500, `drain_stop=idle` 이 기록됐다. 결과 폴더(`results/dry-fix-check`)는 지웠다.

## 3. pilot-1 다시 채점 — 전 → 후 (엔진 × 방향)

`.venv/bin/python -m score --run-id pilot-1 && .venv/bin/python -m report --run-id pilot-1`. LLM · 사람 판정 칸은 그대로 남아 있다(전후 비교 같음).
칸은 「맞은 개수/채점 개수(비율) · 뺀 개수 · 행 판정 분포」다. 시술명의 「뺀 개수」는 기준 없음과 이번에 생긴 겹침을 합친 수다.

**시술명**

| 엔진 | 방향 | 전 | 후 |
|---|---|---|---|
| deepl | X→ko | 12/35 (0.34) · 뺌 0 · 맞음2 빠짐8 해당 없음5 | 7/20 (0.35) · 뺌 15 · 맞음2 빠짐8 해당 없음5 |
| deepl | ko→X | 0/20 (0.00) · 뺌 15 · 빠짐5 해당 없음10 | 0/10 (0.00) · 뺌 25 · 빠짐5 해당 없음10 |
| gpt | X→ko | 5/42 (0.12) · 뺌 0 · 빠짐12 해당 없음6 | 3/24 (0.12) · 뺌 18 · 빠짐12 해당 없음6 |
| gpt | ko→X | 1/24 (0.04) · 뺌 18 · 빠짐6 해당 없음12 | 0/12 (0.00) · 뺌 30 · 빠짐5 **틀림1** 해당 없음12 |
| soniox | X→ko | 3/42 (0.07) · 뺌 0 · 맞음1 빠짐11 해당 없음6 | 2/24 (0.08) · 뺌 18 · 맞음1 빠짐11 해당 없음6 |
| soniox | ko→X | 0/24 (0.00) · 뺌 18 · 빠짐5 틀림1 해당 없음12 | 0/12 (0.00) · 뺌 30 · 빠짐5 틀림1 해당 없음12 |

- 분모가 줄어든 까닭은 모두 겹침 처리다. 행마다 P-068 은 4개에서 2개, F-012 는 3개에서 2개가 됐다.
- 행 판정이 바뀐 칸은 하나다. **ko-zh-Hant P-068 gpt 가 빠짐에서 틀림으로** 바뀌었다. 결과 「Ella Vie的Elravie Lito 2…」에 금지 별칭 Ellavie 가 있다. 고치기 전 1/4 는 짧은 「엘라비에」가 Elravie 로 맞은 것이었다. 지금은 그 자리가 엘라비에 리투오 안에 들어가 덮였다.
- X→ko 에서 고정 표기를 인정해도 pilot-1 에서는 새로 맞은 칸이 없다. P-068 결과가 「LRV RE2O」 · 「엘라 BRE2O」 같은 인식 오류여서 Elravie Re2O 가 없다.

**수치**

| 엔진 | 방향 | 전 | 후 |
|---|---|---|---|
| deepl | X→ko | 3/5 (0.60) · 맞음3 빠짐1 틀림1 | **4/5 (0.80)** · 맞음4 빠짐1 |
| deepl | ko→X | 4/5 (0.80) · 맞음4 틀림1 | **5/5 (1.00)** · 맞음5 |
| gpt | X→ko | 4/6 (0.67) · 맞음4 틀림2 | 4/6 (0.67) · 그대로 |
| gpt | ko→X | 5/6 (0.83) · 맞음5 빠짐1 | 5/6 (0.83) · 그대로 |
| soniox | X→ko | 6/6 (1.00) | 6/6 (1.00) |
| soniox | ko→X | 6/6 (1.00) | 6/6 (1.00) |

(해당 없음 행 수는 전후가 같다: deepl 10 · gpt 12 · soniox 12)

다시 만든 파일은 `results/pilot-1/scores.json` · `summary.json` 뿐이다. sheet · raw · judge · run.json · usage.json · `data` · `audio` · `check` · `engine` 은 발주서보다 새 파일이 0개다(`find -newer` 로 확인).

## 4. 내가 정한 작은 선택 (설계에 없음 — 뒤집기 쉬움)

1. **더 보낸 무음을 예상 비용에 넣었다.** `extra_silence_ms` 를 기록하고, 같은 값을 `audio_sent_sec` · `estimated_cost` 에 더했다. GPT 는 보낸 오디오 분으로 과금된다고 보았다. 빼려면 `record.py cell_from_run` 의 `sent_sec` 한 줄만 고치면 된다.
2. **덮은 이름이 덮인 이름의 「사용 안 함」 별칭을 물려받는다**(ko→X). 이게 없으면 고치기 전에 「틀림」이던 ko-en P-068 soniox 가 「빠짐」으로 내려간다.
3. **`max_sec` 를 15초로 잡았다.** 발주서에는 「설정값」이라고만 있었다. pilot-1 F-037 에서는 끝 신호 뒤에도 오디오가 4.4초 더 왔다. `idle_sec` 1.5 는 발주서 예시값이다.

또 X→ko 의 이름 표 `accepted` 는 (이름, 원문 언어 X) 줄을 쓴다. 허용 현지명도 원문 언어 것만 인정한다(zh-ko 의 乐提葆는 맞음, ja-ko 는 아님).

## 5. 코디가 돌릴 GPT 재시험 (유료)

pilot-1 에서 자막이 빠진 GPT 칸을 새 실행ID로 다시 돌린다. 같은 run-id 로 돌리면 ok 칸은 건너뛰므로 새 이름을 쓴다.

```sh
cd para/projects/summer-star/interpret-pwa/eval/scripts
.venv/bin/python -m pytest -q tests                       # 53 passed

# 자막 0개 4칸(ko-ja F-037 · ko-ja P-068 · ko-th P-068 · th-ko F-037) + 뒷부분만 온 ko-ja F-012 · ko-th F-012(live-3) — GPT 만
.venv/bin/python -m run --run-id pilot-1-gpt --engines gpt --pairs ko-ja,ko-th,th-ko --sentences F-012,F-037,P-068
#   9칸 · 예상 ≈ 9 × (말 ~5–8초 + 끝 무음 2초 + 더 붙인 무음 ~1.5–5초) ≈ 1.6분 × ($0.034 + 원문 인식 $0.017) ≈ $0.08
#   확인: results/pilot-1-gpt/sheet/*.jsonl 의 gpt.translation 이 끝까지 있는지 · extra_silence_ms · drain_stop(idle 이어야 함, max 면 상한 늘리기)
#         raw/<쌍>/gpt.jsonl 에서 drain_done 줄 뒤에 session.close → closed 순서 · output_transcript.delta 개수 > 0
.venv/bin/python -m score --run-id pilot-1-gpt && .venv/bin/python -m report --run-id pilot-1-gpt
```

- `drain_stop=max` 가 많으면 GPT 가 무음에도 오디오 델타를 계속 낸다는 뜻이다. 그때는 `is_output` 에서 오디오 델타를 빼고 자막 델타만 보는 쪽을 고려한다(사용자 결정 필요).
- 자막이 그래도 0개면 일찍 닫은 것이 원인이 아니다. 그때는 raw 의 오디오 델타 경과 시각과 자막 이벤트를 다시 본다.

## 6. 남은 것

- 원문에서 자리를 못 찾는 이름 4문장(P-058 · P-087 · P-115 · P-116)은 겹침 판단에서 빠진다. 지금처럼 이름마다 센다. forms 를 원문 표기에 맞추는 것은 `data` 수정이라 이번 범위 밖이다.
- 결과 쪽은 아직 자리 단위로 대조하지 않는다. 「Elravie Re2O Fine」 하나만 있어도 Elravie Re2O 도 있는 것으로 본다. 발주서 범위는 원문 쪽 세기였다.
