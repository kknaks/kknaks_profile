# research — LIEE 보이스뱅크 실측 · OpenUtau DiffSinger 입력 텐서

> researcher 리포트 · task `task_ff3b01129f1f` · 코디가 BASE-001 로 끌어올릴 원천.
> 실측 출력과 소스 파일:줄로만 적었다. 열어 보지 못한 것은 「확인 못 함」.

## 머리

| 항목 | 값 |
|---|---|
| 조사 날짜 | 2026-11-17 |
| 받은 릴리스 | 태그 `MM2.8` 「LIEE : Immortal Idol 'Lilia' - JubiLIEE 2025」(published 2025-08-07, Latest) |
| 받은 파일 | `Diffsinger.LIEE.Immortal.Idol.MM.2.8.JubiLIEE.2025.1.1.zip` · 609,269,753 B · sha256 `d9fd90e61186f6397c148e3817832bd547d1f13b2ba7ba3d812efe020328fa12` |
| 풀린 위치 | `~/.local/share/chorus-sing/voicebanks/LIEE/Diffsinger LIEE Immortal Idol (JubiLIEE 2025)/` (665 MB) · 받은 zip 과 바깥 묶음은 `~/.local/share/chorus-sing/voicebanks/_dl/` (1.2 GB) |
| python | 3.14.2 (homebrew 기본) · 3.13.11 · 3.12.11 · 3.11.15 — 각각 uv venv 로 실측(Q8a) |
| onnxruntime | 1.32.0 (CPUExecutionProvider) |
| music21 | 10.5.2 |
| 기타 | numpy 2.5.5 · soundfile 0.14.0 · PyYAML 6.0.3 · onnx(검사용, py3.12 venv) · uv 0.9.28 |
| 기계 | Apple M3 Pro · macOS 15.6.1 |
| OpenUtau 소스 | `https://github.com/stakira/OpenUtau.git` 를 clone 한 것(GitHub API 상 `openutau/OpenUtau` 로 옮겨져 있음 — redirect). 기본 브랜치 HEAD **`08222cb7c48c4ab47faa34a6efc34e2c00898a1e`** (2026-11-15). 아래 파일:줄은 전부 이 커밋 기준, 경로는 `OpenUtau.Core/` 기준 |
| 일회용 스크립트 | scratchpad `/private/tmp/claude-501/-Users-kknaks-orca-workspaces-kknaks-profile-------/4fd4957d-c64a-4d83-ae85-5e144ce2d504/scratchpad/scripts/` — `io.py`(Q4 입출력) · `mini.py`(Q4 연결 실행) · `kodict.py`·`kodict2.py`(Q5) · `score.py`(Q8b) · **`synth.py`(Q10 실제 합성)** |

범위 변경 기록: 처음 지시는 「곡 전체 합성 금지 · 1~2초 wav」였고, 뒤에 `research-instructions-2.md`(사용자 2026-11-17)로 풀렸다. Q1~Q9 는 원래 범위, Q10 은 추가 지시로 했다.

---

## Q1. 약관(TOS)

원문 위치는 셋이다. 내용은 판마다 다르다.

| 판 | 위치 | 날짜 |
|---|---|---|
| (가) 최신 Google Doc | https://docs.google.com/document/d/1t13WKc7VA2Q3G_MppznbAwhl3vLIL2MNPyjVN3kWDDg (README 「Terms of Use」 절이 가리킴. `export?format=txt` 로 받음) | First published 2025-08-12 · Updated 2026-11-10 · Updated 2026-11-11 |
| (나) 릴리스 묶음 PDF | 바깥 zip 안 `Diffsinger LIEE Immortal Idol MM 2.8 (JubiLIEE 2025)/LIEE Terms of Use.pdf` (4쪽) | First published 2025-08-12 (갱신 표기 없음) |
| (다) 레포 README | https://github.com/julieraptor/DIFFSINGER-LIEE-Immortal-Idol 「Terms of Use」·「Disclaimer」 절 (면책 요지 + (가) 링크) | — |

요지(원문 문장 기준, 해석 없이):

- 비용: 「There is no payment required to use LIEE's voice」 — (가)·(나) p.2
- 사용 범위: 「You are free to use the Database for individual commercial, non-commercial, and corporate use.」 — (가)·(나) p.2
- 생성 음성: 「You are free to edit the exported audio files output from this Database.」 「You can use exported audio files using the Database in commercial or non-commercial works, without the Creator's permission.」 — (가)·(나) p.2
- 크레딧: 「When using LIEE as a vocalist (as a main vocalist or background vocalist), LIEE must be mentioned in the description (such as a social media post, video description, or song credits list), credited as "LIEE".」 — (가)·(나) p.2
- 재배포·판매: 「LIEE is provided for free. You cannot sell the Database or raw data or monetize the usage of LIEE's Database or raw data.」 — (가) 에만 있음(2026-11-11 추가된 "raw data" 정의 포함: 「"Raw data" refers to contents of distributions of LIEE's Database (in .zip archives or otherwise), including .onnx, .yaml, and audio from singing and speech corpuses.」)
- 보코더는 별도 라이선스: `dsvocoder/NOTICE.txt` — OpenVPI 「DiffSinger Community Vocoder」, **CC BY-NC-SA 4.0**, 재배포 시 라이선스·NOTICE 동봉, 판매 금지.

**우리 PoC 에 걸리는 조항 3개는 원문 그대로 「정할 것」 1번에 올렸다.** 코디 회신(「계속 진행 · 해석 없이 인용 · 사용 여부는 사용자가 정한다」)과 추가 지시 2(「조항은 나중에 생각한다」)에 따라 멈추지 않았다.

---

## Q2. 받기 · 폴더 구조

릴리스 목록(`gh release list` · `gh api .../releases`):

| 태그 | 이름 | 날짜 | 자산 |
|---|---|---|---|
| `MM2.8` (Latest) | LIEE : Immortal Idol 'Lilia' - JubiLIEE 2025 | 2025-08-07 | `...MM.2.8.JubiLIEE.2025.1.1.zip` 609,269,753 B · `...MM.2.8.JubiLIEE.2025.zip` 608,169,560 B |
| `v0.0.4(3)-db` (Pre-release) | 0.0.4 (3) PROOF OF CONCEPT 1 | 2023-12-23 | `LIEE_Immortal.Idol.0.0.4.3.PROOF.OF.CONCEPT.1.zip` 646,355,438 B |

고른 것: `MM2.8` 의 **1.1** zip. 릴리스 노트 첫 줄이 「JubiLIEE 2025 1.1 is the latest release which contains installation instructions, Terms of Use, and a corrected dsdict-fil.yaml.」. 언어별로 나뉜 릴리스는 없다(한 묶음이 다국어).
README 에는 더 새 판 「LIEE (理詠) 'Lilikha' ver. 20261015」 가 「Test Distribution available on request」 로만 적혀 있고 공개 릴리스는 없다.

zip 은 **두 겹**이다: 바깥 zip = `Installation Instructions.txt` · `LIEE Terms of Use.pdf` · `readme.txt` · 안쪽 zip 1개(608,165,433 B). 안쪽 zip 을 푼 것이 보이스뱅크다.

트리(`art/` 그림 파일은 생략, 크기 B):

```
Diffsinger LIEE Immortal Idol (JubiLIEE 2025)/
├── character.yaml                 249
├── character.txt                  206
├── dsconfig.yaml                  658      ← acoustic 설정
├── dictionary-mm.txt              420
├── mm_ac_2.8.liee.onnx    245,572,911      ← acoustic
├── mm_ac_2.8.phonemes.json        896
├── mm_ac_2.8.languages.json        15
├── Sample (UST by Makku).wav  619,476
├── art/ (png 들, _Credits.txt)
├── Phonemizers/  DIFF_PL_phonemiser.dll 1,655,808 · diffs_vi_tgm.dll 6,656 ·
│                 DiffSingerFilipinoPhonemizer_julieraptor.dll 1,795,584 · MillefeuillePhonemizer.dll 2,765,312 · _Credits.txt 178
├── dsdur/
│   ├── dsconfig.yaml              273
│   ├── mm_tm_2.8.liee.linguistic.onnx  51,479,976
│   ├── mm_tm_2.8.liee.dur.onnx         14,341,523
│   ├── mm_tm_2.8.phonemes.json    896 · mm_tm_2.8.languages.json 15 · dictionary-mm.txt 420
│   └── dsdict.yaml 17,374 · dsdict-ko.yaml 107,093 · -en 10,563 · -ja 11,812 · -zh 36,583 · -vi 213,224 ·
│       -fil 10,480 · -tl 10,412 · -es 2,704 · -de 3,287 · -fr 2,569 · -it 2,665 · -pl 4,538 · -pt 3,805 · -pt-eu 3,807 · -ru 3,044 · -zh-yue 3,317
├── dspitch/
│   ├── dsconfig.yaml              327
│   ├── mm_ap_2.8_a.pascal.linguistic.onnx  25,471,338
│   ├── mm_ap_2.8_a.pascal.pitch.onnx      127,421,982
│   ├── mm_ap_2.8_a.phonemes.json  836 · mm_ap_2.8_a.languages.json 15 · dictionary-mm.txt 420
│   └── dsdict.yaml 17,374 · dsdict-ko.yaml 107,093 · dsdict-fil.yaml 10,480
├── dsvariance/
│   ├── dsconfig.yaml              379
│   ├── mm_vr_2.8.liee.linguistic.onnx  25,533,804
│   ├── mm_vr_2.8.liee.variance.onnx    15,368,536
│   ├── mm_vr_2.8.phonemes.json    896 · mm_vr_2.8.languages.json 15 · dictionary-mm.txt 420
│   └── dsdict.yaml 17,374 · dsdict-ko.yaml 107,093 · dsdict-fil.yaml 10,480
└── dsvocoder/
    ├── vocoder.yaml               193
    ├── nsf_hifigan.onnx                          56,769,320   ← vocoder.yaml 이 가리킴
    ├── pc_nsf_hifigan_44.1k_hop512_128bin_2025.02.onnx  56,616,643  ← 어떤 yaml 도 가리키지 않음
    └── NOTICE.txt                4,103
```

같은 파일 확인: `dsdict-ko.yaml` 세 벌(dsdur/dspitch/dsvariance)은 `cmp` 동일. `mm_tm_2.8.phonemes.json` = `mm_vr_2.8.phonemes.json` = `mm_ac_2.8.phonemes.json` (`diff` 동일). `mm_ap_2.8_a.phonemes.json` 만 다르다(Q3·Q9).

---

## Q3. 설정 값

### 원문

`character.yaml`
```yaml
singer_type: diffsinger
text_file_encoding: utf-8
image: art\icon\icon_2025.png
portrait: art\fullbody\LIEE_immortalIdol_2025.png
portrait_opacity: 0.6
portrait_height: 720
default_phonemizer: OpenUtau.Core.DiffSinger.DiffSingerPhonemizer
```
`character.txt`: `name=LIEE : Immortal Idol MM 2.8 (JubiLIEE 2025)` · `author=PixPrucer` · `voice=julieraptor` · `version=MM v2.8` · `sample=Sample (UST by Makku).wav`

루트 `dsconfig.yaml`
```yaml
phonemes: mm_ac_2.8.phonemes.json
languages: mm_ac_2.8.languages.json
use_lang_id: false
acoustic: mm_ac_2.8.liee.onnx
hidden_size: 256
vocoder: pc_nsf_hifigan_44.1k_hop512_128bin_2025.02
augmentation_args:
  random_pitch_shifting:
    range: [-5.0, 5.0]
use_key_shift_embed: true
use_speed_embed: true
use_energy_embed: false
use_breathiness_embed: false
use_voicing_embed: false
use_tension_embed: true
use_continuous_acceleration: true
use_variable_depth: false
max_depth: 1.0
sample_rate: 44100
hop_size: 512
win_size: 2048
fft_size: 2048
num_mel_bins: 128
mel_fmin: 40
mel_fmax: 16000
mel_base: e
mel_scale: slaney
```
`dsdur/dsconfig.yaml`
```yaml
phonemes: mm_tm_2.8.phonemes.json
languages: mm_tm_2.8.languages.json
use_lang_id: false
linguistic: mm_tm_2.8.liee.linguistic.onnx
hidden_size: 256
predict_dur: true
dur: mm_tm_2.8.liee.dur.onnx
use_continuous_acceleration: true
sample_rate: 44100
hop_size: 512
```
`dspitch/dsconfig.yaml`
```yaml
phonemes: mm_ap_2.8_a.phonemes.json
languages: mm_ap_2.8_a.languages.json
use_lang_id: false
linguistic: mm_ap_2.8_a.pascal.linguistic.onnx
hidden_size: 256
predict_dur: false
pitch: mm_ap_2.8_a.pascal.pitch.onnx
use_expr: true
use_note_rest: true
use_continuous_acceleration: true
sample_rate: 44100
hop_size: 512
```
`dsvariance/dsconfig.yaml`
```yaml
phonemes: mm_vr_2.8.phonemes.json
languages: mm_vr_2.8.languages.json
use_lang_id: false
linguistic: mm_vr_2.8.liee.linguistic.onnx
hidden_size: 256
predict_dur: false
variance: mm_vr_2.8.liee.variance.onnx
predict_energy: true
predict_breathiness: true
predict_voicing: true
predict_tension: true
use_continuous_acceleration: true
sample_rate: 44100
hop_size: 512
```
`dsvocoder/vocoder.yaml`
```yaml
name: mm_finetune
model: nsf_hifigan.onnx
sample_rate: 44100
hop_size: 512
win_size: 2048
fft_size: 2048
num_mel_bins: 128
mel_fmin: 40
mel_fmax: 16000
mel_base: e
mel_scale: slaney
```
(`pitch_controllable` 키 없음 → 기본 false, `DiffSingerVocoder.cs:98`)

`*.languages.json` 네 벌 모두 `{"mm": 1}`. `speakers` 키는 어느 dsconfig 에도 **없다**(단일 화자, embed 파일 없음).

### 키별 용도(OpenUtau)

| 키 | 값 | 무엇에 쓰이나 | 근거 |
|---|---|---|---|
| `phonemes` | json 경로 | 음소→토큰 ID 사전. 확장자 `.json` 이면 dict, 아니면 줄 번호 | `DiffSinger/DiffSingerUtils.cs:364-385` · 로딩 `DiffSinger/DiffSingerSinger.cs:113-128` · 토큰화 `:274-285` |
| `languages` / `use_lang_id` | json / **false** | true 일 때만 `languages` 입력 텐서를 만든다. 음소 `xx/ph` 의 접두사로 ID 조회 | `DiffSingerSinger.cs:131-144` · `DiffSingerRenderer.cs:313-321` · `DiffSingerUtils.cs:392-397` |
| `acoustic` | onnx 경로 | acoustic 세션 | `DiffSingerSinger.cs:189-201` |
| `vocoder` | `pc_nsf_hifigan_...2025.02` | **보이스뱅크에 `dsvocoder/vocoder.yaml` 이 있으면 쓰이지 않는다.** 없을 때만 설치된 의존성 이름으로 찾는다 | `DiffSingerSinger.cs:203-235` (208-210 이 dsvocoder 우선) |
| `speakers` / `hidden_size` | 없음 / 256 | speakers 있을 때 `.emb` 를 읽어 `spk_embed` 를 만든다(혼합은 voice color 곡선 가중합) | `DiffSingerSpeakerEmbedManager.cs:26,41,86-98,103-139` · `DiffSingerRenderer.cs:323-327` |
| `use_key_shift_embed` + `augmentation_args.random_pitch_shifting.range` | true · [-5, 5] | acoustic 입력 `gender` 를 만든다. GENC 곡선(100=12반음)을 range 로 스케일 | `DiffSingerRenderer.cs:330-341` · `DiffSingerConfig.cs:15-25,41-42` |
| `use_speed_embed` | true | acoustic 입력 `velocity` = 2^((VELC−100)/100), 곡선 없으면 1 | `DiffSingerRenderer.cs:346-360` |
| `use_energy/breathiness/voicing/tension_embed` | F/F/F/**T** | 하나라도 true 면 variance 모델을 돌리고 해당 곡선만 acoustic 에 넣는다. LIEE 는 `tension` 하나 | `DiffSingerRenderer.cs:363-466` |
| `use_continuous_acceleration` | true | true 면 `steps`(int64) 입력, false 면 `speedup` 입력 | `DiffSingerRenderer.cs:286-311` · `DiffSingerVariance.cs:244-256` · `DiffSingerPitch.cs:375-383` |
| `use_variable_depth` / `max_depth` | false / 1.0 | true 일 때만 `depth` 입력. LIEE acoustic 에 `depth` 입력이 실제로 없다(Q4) | `DiffSingerConfig.cs:59-78` · `DiffSingerRenderer.cs:113-125,287-293` |
| `sample_rate` · `hop_size` | 44100 · 512 | 프레임 길이 `frameMs = 1000·hop/sr` = **11.6100 ms** | `DiffSingerConfig.cs:123-125` · `DiffSingerVocoder.cs:54-56` |
| `win_size` · `fft_size` · `num_mel_bins` · `mel_fmin/fmax` · `mel_scale` | 2048 · 2048 · 128 · 40/16000 · slaney | 추론에는 안 쓴다. vocoder.yaml 과 **일치 검사**만(불일치 시 예외) | `DiffSingerRenderer.cs:171-241` |
| `mel_base` | e (양쪽) | 다르면 mel 에 2.30259 또는 0.434294 를 곱한다. LIEE 는 같아서 변환 없음 | `DiffSingerRenderer.cs:484-502` |
| `predict_dur` (dsdur) | true | 이 dsconfig 의 linguistic 이 `word_div`·`word_dur` 를 받는다 | `DiffSingerConfig.cs:90-91` · `DiffSingerBasePhonemizer.cs:398-420` |
| `dur_type` | 없음 | 없으면 dur 모델 입력에 `word_div` 가 있는지 보고 정한다. LIEE dur 모델엔 없음 → 단어 입력 안 줌 | `DiffSingerBasePhonemizer.cs:459-468` |
| `predict_dur` (dspitch·dsvariance) | false | linguistic 이 `ph_dur` 를 받는다 | `DiffSingerPitch.cs:132-146` · `DiffSingerVariance.cs:146-160` |
| `use_expr` / `use_note_rest` (dspitch) | true / true | pitch 입력 `expr`(PEXP 곡선/100, 없으면 1)·`note_rest` | `DiffSingerPitch.cs:292-305,315-319` |
| `predict_energy/breathiness/voicing/tension` (dsvariance) | 모두 true | 해당 입력을 0 으로 채워 넣고, `retake` 를 (1,T,4) 로 | `DiffSingerVariance.cs:209-243` |
| steps 기본값 | acoustic 20 · variance 20 · pitch 10 · depth 1.0 | OpenUtau 환경설정 기본값 | `Util/Preferences.cs:195-198` |

---

## Q4. 모델 입출력 실측

### get_inputs / get_outputs (실측 출력 그대로, `scripts/io.py`)

```
### dsdur/mm_tm_2.8.liee.dur.onnx  (14,341,523 B)
  ir_version 8 opsets [('ai.onnx', 15)] producer pytorch 1.13.1
  IN  encoder_out tensor(float) [1, 'n_tokens', 256]
  IN  x_masks tensor(bool) [1, 'n_tokens']
  IN  ph_midi tensor(int64) [1, 'n_tokens']
  OUT ph_dur_pred tensor(float) [1, 'n_tokens']
### dsdur/mm_tm_2.8.liee.linguistic.onnx  (51,479,976 B)
  ir_version 8 opsets [('ai.onnx', 15)] producer pytorch 1.13.1
  IN  tokens tensor(int64) [1, 'n_tokens']
  IN  word_div tensor(int64) [1, 'n_words']
  IN  word_dur tensor(int64) [1, 'n_words']
  OUT encoder_out tensor(float) [1, 'n_tokens', 256]
  OUT x_masks tensor(bool) [1, 'n_tokens']
### dspitch/mm_ap_2.8_a.pascal.linguistic.onnx  (25,471,338 B)
  ir_version 8 opsets [('ai.onnx', 15)] producer pytorch 1.13.1
  IN  tokens tensor(int64) [1, 'n_tokens']
  IN  ph_dur tensor(int64) [1, 'n_tokens']
  OUT encoder_out tensor(float) [1, 'n_tokens', 256]
  OUT x_masks tensor(bool) [1, 'n_tokens']
### dspitch/mm_ap_2.8_a.pascal.pitch.onnx  (127,421,982 B)
  ir_version 8 opsets [('ai.onnx', 15), ('ai.onnx', 15), ('ai.onnx', 15)] producer pytorch 1.13.1
  IN  encoder_out tensor(float) [1, 'n_tokens', 256]
  IN  ph_dur tensor(int64) [1, 'n_tokens']
  IN  note_midi tensor(float) [1, 'n_notes']
  IN  note_rest tensor(bool) [1, 'n_notes']
  IN  note_dur tensor(int64) [1, 'n_notes']
  IN  pitch tensor(float) [1, 'n_frames']
  IN  expr tensor(float) [1, 'n_frames']
  IN  retake tensor(bool) [1, 'n_frames']
  IN  steps tensor(int64) []
  OUT pitch_pred tensor(float) [1, 'n_frames']
### dsvariance/mm_vr_2.8.liee.linguistic.onnx  (25,533,804 B)
  ir_version 8 opsets [('ai.onnx', 15)] producer pytorch 1.13.1
  IN  tokens tensor(int64) [1, 'n_tokens']
  IN  ph_dur tensor(int64) [1, 'n_tokens']
  OUT encoder_out tensor(float) [1, 'n_tokens', 256]
  OUT x_masks tensor(bool) [1, 'n_tokens']
### dsvariance/mm_vr_2.8.liee.variance.onnx  (15,368,536 B)
  ir_version 8 opsets [('ai.onnx', 15), ('ai.onnx', 15), ('ai.onnx', 15)] producer pytorch 1.13.1
  IN  encoder_out tensor(float) [1, 'n_tokens', 256]
  IN  ph_dur tensor(int64) [1, 'n_tokens']
  IN  pitch tensor(float) [1, 'n_frames']
  IN  energy tensor(float) [1, 'n_frames']
  IN  breathiness tensor(float) [1, 'n_frames']
  IN  voicing tensor(float) [1, 'n_frames']
  IN  tension tensor(float) [1, 'n_frames']
  IN  retake tensor(bool) [1, 'n_frames', 4]
  IN  steps tensor(int64) []
  OUT energy_pred tensor(float) [1, 'n_frames']
  OUT breathiness_pred tensor(float) [1, 'n_frames']
  OUT voicing_pred tensor(float) [1, 'n_frames']
  OUT tension_pred tensor(float) [1, 'n_frames']
### dsvocoder/nsf_hifigan.onnx  (56,769,320 B)
  ir_version 8 opsets [('ai.onnx', 15)] producer pytorch 1.13.1
  IN  mel tensor(float) [1, 'n_frames', 128]
  IN  f0 tensor(float) [1, 'n_frames']
  OUT waveform tensor(float) [1, 'n_samples']
### dsvocoder/pc_nsf_hifigan_44.1k_hop512_128bin_2025.02.onnx  (56,616,643 B)
  ir_version 8 opsets [('ai.onnx', 15)] producer pytorch 1.13.1
  IN  mel tensor(float) [1, 'n_frames', 128]
  IN  f0 tensor(float) [1, 'n_frames']
  OUT waveform tensor(float) [1, 'n_samples']
### mm_ac_2.8.liee.onnx  (245,572,911 B)
  ir_version 8 opsets [('ai.onnx', 15), ('ai.onnx', 15)] producer pytorch 1.13.1
  IN  tokens tensor(int64) [1, 'n_tokens']
  IN  durations tensor(int64) [1, 'n_tokens']
  IN  f0 tensor(float) [1, 'n_frames']
  IN  tension tensor(float) [1, 'n_frames']
  IN  gender tensor(float) [1, 'n_frames']
  IN  velocity tensor(float) [1, 'n_frames']
  IN  steps tensor(int64) []
  OUT mel tensor(float) [1, 'n_frames', 128]
```

모든 모델: ONNX IR 8 · opset 15 · pytorch 1.13.1 로 export. `languages` · `spk_embed` · `depth` · `speedup` 입력은 **어느 모델에도 없다**.

### CPU 실행(연결 실행, `scripts/mini.py`)

더미 대신 「엄마가」 3음(C4·F4·G4, 4분음표 @80bpm)을 실제 모양으로 만들어 dur → pitch → variance → acoustic → vocoder 두 종을 한 번씩 이어 돌렸다. steps 는 OpenUtau 기본값(pitch 10 · variance 20 · acoustic 20). 실측 출력:

```
dur tokens [11, 1, 50, 50, 14, 39, 14] word_div [1, 3, 2, 1] word_dur [44, 64, 65, 64]
load dsdur/mm_tm_2.8.liee.linguistic.onnx: 0.08s
load dsdur/mm_tm_2.8.liee.dur.onnx: 0.01s
RUN dur.linguistic: 0.005s -> [('encoder_out', [1, 7, 256], 'float32'), ('x_masks', [1, 7], 'bool')]
RUN dur: 0.001s -> [('ph_dur_pred', [1, 7], 'float32')]
ph_dur_pred(frames) [43.81, 40.62, 11.87, 9.76, 54.2, 8.45, 62.76]
phones ['A', 'm', 'm', 'a', 'g', 'a'] dur_ms [489.4, 143.1, 117.5, 648.8, 101.2, 750.0]
padded ph_dur frames [8, 43, 12, 10, 56, 9, 64, 8] T 210
load dspitch/mm_ap_2.8_a.pascal.linguistic.onnx: 0.04s
load dspitch/mm_ap_2.8_a.pascal.pitch.onnx: 0.16s
RUN pitch.linguistic: 0.002s -> [('encoder_out', [1, 8, 256], 'float32'), ('x_masks', [1, 8], 'bool')]
RUN pitch(steps=10, scalar): 0.263s -> [('pitch_pred', [1, 210], 'float32')]
RUN pitch(steps shape [1]): 0.271s -> [('pitch_pred', [1, 210], 'float32')]
steps shape [1] accepted
pitch_pred semitone range 58.67255783081055 71.32164001464844
load dsvariance/mm_vr_2.8.liee.linguistic.onnx: 0.04s
load dsvariance/mm_vr_2.8.liee.variance.onnx: 0.03s
RUN variance.linguistic: 0.004s -> [('encoder_out', [1, 8, 256], 'float32'), ('x_masks', [1, 8], 'bool')]
RUN variance(steps=20): 0.122s -> [('energy_pred', [1, 210], ...), ('breathiness_pred', [1, 210], ...), ('voicing_pred', [1, 210], ...), ('tension_pred', [1, 210], ...)]
  energy: min -85.70 max -12.56
  breathiness: min -85.88 max -34.08
  voicing: min -95.71 max -12.58
  tension: min -4.94 max 2.90
load mm_ac_2.8.liee.onnx: 0.21s
RUN acoustic(steps=20): 1.010s -> [('mel', [1, 210, 128], 'float32')]
mel range -11.648186683654785 1.5969443321228027
load dsvocoder/nsf_hifigan.onnx: 0.04s
RUN vocoder nsf_hifigan.onnx: 0.436s -> [('waveform', [1, 107520], 'float32')]
  samples 107520 = T*hop? 107520 ; 2.438s ; peak 0.417
load dsvocoder/pc_nsf_hifigan_44.1k_hop512_128bin_2025.02.onnx: 0.04s
RUN vocoder pc_nsf_hifigan_44.1k_hop512_128bin_2025.02.onnx: 0.392s -> [('waveform', [1, 107520], 'float32')]
  samples 107520 = T*hop? 107520 ; 2.438s ; peak 0.428
real 3.41s · user 13.21s · max RSS 920,600,576 B
```

- 아홉 모델 전부 CPU 에서 돌았다. 파이프라인이 끝까지 돈다(wav 2.438 s, 44.1 kHz). 결과: scratchpad `out/eommaga_nsf_hifigan.wav` · `out/eommaga_pc_nsf_hifig.wav`.
- vocoder 출력 샘플 수 = 프레임 수 × 512 (정확히 일치).
- `steps` 는 ONNX 상 스칼라 `[]` 이지만 OpenUtau 처럼 shape `[1]` 로 넣어도 onnxruntime 1.32 가 받았다(pitch 에서 확인).
- 소리 품질은 평가하지 않았다.

---

## Q5. 한국어 음소 체계

- 사전: `dsdur/dsdict-ko.yaml` (107,093 B · 4,965줄). 같은 파일이 `dspitch/`·`dsvariance/` 에도 있다(동일). 구조 `entries:`(grapheme → phonemes) + `symbols:`(symbol → type).
- 항목 2,534개 = 한글 1음절 **2,350개**(KS X 1001 완성형 수와 같음 · 가능한 11,172 중) + 일본어 가나 184개(`# HIRAGANA` 4704줄부터). 여러 음절 단어 항목은 없다.
- **언어 접두사 없음.** 음소는 `ko/a` 가 아니라 `a` 다. `use_lang_id: false`, languages.json 은 `{"mm": 1}` 하나뿐이라 언어 ID 매핑도 쓰이지 않는다. OpenUtau 는 접두사 없는 음소가 사전·토큰표에 있으면 그대로 쓰고, 없을 때만 `ko/` 를 붙여 본다(`DiffSinger/DiffSingerBasePhonemizer.cs:180-192`).
- 음소 토큰표(acoustic·dur·variance 공통 `mm_*.phonemes.json`): 72개, ID 1~72 (`A`=1, `AP`=2, ..., `SP`=11, ..., `zh`=72). 0 번은 비어 있다.
- 한국어 항목이 실제로 쓰는 음소 26개: `A L O a b ch cl cz d d0 dZ e g hh i j jh k m n ng p r s sh t`

`symbols:` 의 type(한국어에 쓰이는 것): vowel = `a e i A O`(+ `SP AP`) · liquid(=glide 취급, `Api/G2pDictionary.cs:78`) = `L j` · 나머지는 stop.

사전에서 셈한 자모→음소(scripts `kodict2.py`, 숫자는 그렇게 쓰인 음절 수):

| 초성 | 음소 | | 중성 | 음소 | | 종성 | 음소 |
|---|---|---|---|---|---|---|---|
| ㄱ | g | | ㅏ | a | | ㄱ ㄲ ㄳ ㄺ ㅋ | g |
| ㄲ | cl g (k 1) | | ㅐ ㅔ | e | | ㄴ ㄵ ㄶ | n |
| ㄴ | n | | ㅑ | j a (a 7) | | ㄷ | d0 28 · t 7 · d 1 |
| ㄷ | d0 (d 3) | | ㅒ ㅖ | j e | | ㄹ ㄽ ㄾ ㅀ | r |
| ㄸ | cl d0 | | ㅓ | **A** | | ㄻ ㅁ | m |
| ㄹ | r | | ㅕ ㅛ | j A | | ㅂ ㅄ ㅍ ㄿ | b (ㄼ 는 r 5 · b 4) |
| ㅁ | m | | ㅗ | **A** (ㅓ와 같음) | | ㅅ | d0 162 · t 36 · 기타 2 |
| ㅂ | b | | ㅘ | L a | | ㅆ | d0 44 · dZ 40 · t 22 |
| ㅃ | cl b | | ㅙ ㅚ ㅞ | L e | | ㅇ | ng |
| ㅅ | s (sh 11) | | ㅜ ㅡ | **O** (둘이 같음) | | ㅈ ㅊ ㅌ ㅎ | d0 대부분 · t 일부 |
| ㅆ | cl s (cl sh 12) | | ㅝ | L A | | | |
| ㅇ | (없음) | | ㅟ | L i | | | |
| ㅈ | jh (jh cz 22) | | ㅠ | j O | | | |
| ㅉ | dZ (ch 17) | | ㅢ | i 25 · O i 5 | | | |
| ㅊ | ch | | ㅣ | i | | | |
| ㅋ ㅌ ㅍ ㅎ | k · t · p · hh | | | | | | |

비원어민 방식: 릴리스 노트는 Recording Languages 에 Korean 을 넣고 「special thanks ... naff_san (Korean)」. 레포 README(현재판, 'Lilikha' 기준) 표는 Korean 을 「DIFFS KO (Cardroid6) | External | Native」 로 적는다 — 「External」 은 보이스 제공자가 녹음하지 않은 외부 데이터라는 뜻으로 README 가 정의한다. MM2.8 의 한국어 데이터 출처가 어느 쪽인지는 **확인 못 함**(README 표가 Lilikha 판 기준인지 MM2.8 기준인지 문서상 분명하지 않음). 실물로 보이는 것: 한국어 전용 음소는 따로 없고 다국어 공통 음소 72개 위에 한국어를 얹은 사전이며, ㅗ/ㅓ·ㅜ/ㅡ·ㅐ/ㅔ 를 같은 음소로 묶는다.

---

## Q6. 한국어 phonemizer 로직

OpenUtau 에 DiffSinger 한국어 phonemizer 가 **둘** 있고, 둘 다 표시 이름이 「DIFFS KO」 다.

| 클래스 | 속성 | 사전 | 음운 변동 |
|---|---|---|---|
| `DiffSingerKoreanPhonemizer` | `[Phonemizer("DiffSinger Korean Phonemizer", "DIFFS KO","EX3", language:"KO")]` `DiffSinger/Phonemizers/DiffSingerKoreanPhonemizer.cs:8` | `dsdict-ko.yaml` (:11) | **있음** — `KoreanPhonemizerUtil.RomanizeNotes(groups, false)` (:20) |
| `DiffSingerKoreanG2PPhonemizer` | `[Phonemizer("DiffSinger Korean G2P Phonemizer", "DIFFS KO", language: "KO", author: "Cardroid6")]` `DiffSinger/Phonemizers/DiffSingerKoreanG2PPhonemizer.cs:6` | `dsdict-ko.yaml` 먼저, 없으면 내장 `KoreanG2p`(ML g2p) | 사전에 있는 음절은 **변동 없이** 음절 단위 조회(`DiffSingerG2pPhonemizer.cs:45-128` · G2pFallbacks 순서) |

LIEE README 가 가리키는 것은 「DIFFS KO (Cardroid6)」 = 두 번째다. 릴리스 노트는 「DIFFS KR」 이라 적었다. 원안(`CLAUDE_CODE_PROMPT.md`)은 첫 번째(`DiffSingerKoreanPhonemizer`)를 참고하라고 한다. → 「정할 것」.

### EX3(`DiffSingerKoreanPhonemizer`) 순서

1. `MachineLearningPhonemizer.SetUp` 이 먼저 한 번 원래 가사로 모든 프레이즈를 처리하고(`MachineLearningPhonemizer.cs:20-60`), 그다음 한국어 phonemizer 가 가사를 바꾼 뒤 **다시** 처리해 결과를 덮어쓴다(`DiffSingerKoreanPhonemizer.cs:15-37`).
2. 가사 변동(`KoreanPhonemizerUtil.cs:1264-1336` `RomanizeNotes`): 그룹(가사 음 + 뒤따르는 `+` 음)마다 앞·뒤 이웃을 보고 `Variate(prev, note, next)`(:757-990) 를 부른다. 이웃은 **시간상 붙어 있을 때만**(앞 그룹 끝 == 현재 시작, 현재 끝 == 다음 시작) 이웃으로 친다(:1292-1307). 다음 가사가 한글이 아니면 이웃 없음(:1285-1290). 결과를 다시 한 음절 한글로 합쳐(`Merge`, :376-397, 초성 빈칸은 ㅇ) 가사를 바꾼다(`_modifyLyrics=false` 경로, :1325).
   - 분해 `Separate` :284-325 (초 19 · 중 21 · 종 28, 표 :23-34)
   - 두 음절 규칙 `Variate(first, next)` :423-632, 적용 순서: ①ㅎ 앞 연음·ㅎ탈락(:429-438) → 겹받침 연음(:440-494) ②유기음화·ㅎ탈락(:497-516) ③된소리 1(겹받침 뒤, :521-525) ④음절 끝소리·자음군 단순화(:527-538) ⑤된소리 2(예사소리+예사소리, :542-546) ⑥유기음화 2(:554-563) ⑦연음 2(:565-569) ⑧비음화 ㄱㄷㅂ→ㅇㄴㅁ(:572-582) ⑨유음화(:584-591) ⑩「ㄹ비음화」(:593-597) ⑪ㄴ+ㄱ→ㅇ(:600-603)
   - 끝 음절(다음 이웃 없음) `Variate(char)` :643-703 — 자음군 단순화·평파열음화만
   - 세 이웃 조합: 앞만 있음 → `Variate1(Variate2(prev, cur)[cur])`(:903-916) · 둘 다 → `Variate2(Variate2(prev,cur)[cur], next)[cur]`(:951-964) · 뒤만 → `Variate2(cur, next)[cur]`(:837-868) · 없음 → `Variate1(cur)`(:966-989). 앞 이웃은 **변동 전 원래 가사**로 본다.
   - 가사 끝 `.`(연음 위치 지정)·앞 `!`(이웃 끊기) 표기도 처리한다(:781-812).
3. 음절 → 음소: `GetSymbols` 우선순위 = phonetic hint → 사전(`g2p.Query(lyric)`) → 가사를 음소 나열로 해석 → 없음(`DiffSingerBasePhonemizer.cs:207-231`). 사전은 dsdur 폴더의 `dsdict-ko.yaml`, 없으면 `dsdict.yaml`(:138-170, rootPath = `dsdur`, :87).
4. 음표 배분 `ProcessWord`(:262-304): 모음(또는 「자음-glide-모음」의 glide)이 음표의 시작점이 된다(:283-292). 시작점 앞의 자음은 **앞 음표 묶음**으로 들어간다(:384 `phrasePhonemes[^1].Phonemes.AddRange(wordPhonemes[0].Phonemes)`) — 즉 다음 음절 초성이 앞 음표 끝에 걸친다. 모음이 하나도 없으면 첫 음소가 시작점(:280-282).
5. 멜리스마 `+`: 그룹의 뒤따르는 음(`+` 가사)은 같은 단어로 묶인다. 모음 수만큼만 음표에 시작점을 주고(`nonExtensionNotes`, `+~`·`+*` 만 제외, :255-256,278), 남는 `+` 음은 시작점이 없어 앞 모음이 다음 그룹 시작까지 늘어난다. 결과 출력 시 `+` 로 시작하는 그룹은 건너뛴다(:521-523). pitch 모델에서는 `+` 음도 음표 하나로 들어가고 rest 여부는 앞 음을 따른다(`DiffSingerPitch.cs:207-210`).
6. 프레이즈: 붙어 있는 그룹끼리 한 프레이즈, 쉼표(틈)가 있으면 끊는다(`MachineLearningPhonemizer.cs:33-50`). 프레이즈 맨 앞에 SP + 500 ms 여유(`DiffSingerBasePhonemizer.cs:353,360-362,390-392`).
7. 음소↔음표 경계: dur 예측값(프레임)을 음표 경계 사이에 비례 늘림(stretch)으로 맞춘다. 첫 음표 앞 자음은 예측 길이 그대로(ratio = frameMs) 첫 음표 시작에서 끝나게 놓는다(:490-510).

### 「엄마가 섬그늘에 굴따러 가면」 — 실행으로 얻은 것

`synth.py` 가 위 로직을 파이썬으로 옮긴 것이고, 그 실행 출력이다(**손으로 푼 것이 아니라 실행 결과**. 다만 C# 원본을 실행한 것은 아니다 — 옮긴 코드의 결과).

악보에서 「에」(7마디, 8마디까지 붙임줄) 뒤 8마디 3박이 쉼표라 프레이즈가 둘로 나뉜다. 그래서 「에」↔「굴」은 이웃이 아니다.

```
phrase 1: m5-7 '엄마가섬그늘에' -> '엄마가섬그느레'
   phonemes: A m m a g a s A m g O n O r e
phrase 2: m9-11 '굴따러가면' -> '굴따러가면'
   phonemes: g O r cl d0 a r A g a m j A n
```

음절별: 엄[A m] 마[m a] 가[g a] 섬[s A m] 그[g O] 늘→느[n O] 에→레[r e] / 굴[g O r] 따[cl d0 a] 러[r A] 가[g a] 면[m j A n]
- 「늘에」 → 「느레」: 연음(:440-494 의 마지막 else, ㄹ 이 다음 초성으로)
- 「엄마」 의 `m m`: 엄 종성 m + 마 초성 m 이 그대로 둘. 마의 m 은 4단계 규칙으로 「엄」 음표 묶음 끝에 붙는다.
- 「면」: `m j A n` 에서 j(glide)가 시작점 → m 은 앞 「가」 음표 끝으로.

---

## Q7. 입력 텐서 만드는 법(OpenUtau)

프레임 길이: `frameMs = 1000·hop_size/sample_rate` (`DiffSingerConfig.cs:123-125`, vocoder 쪽 `DiffSingerVocoder.cs:54-56`). acoustic 렌더는 **vocoder 의** frameMs 를 쓴다(`DiffSingerRenderer.cs:244`). dur/pitch/variance 는 각자 dsconfig 의 값(`DiffSingerBasePhonemizer.cs:110` · `DiffSingerPitch.cs:74` · `DiffSingerVariance.cs:88`). LIEE 는 모두 11.6100 ms.

ms → 프레임 반올림(공통): **누적 합으로** `round(누적ms/frameMs + 0.5, MidpointRounding.ToEven)` 를 구해 앞 값과의 차이를 낸다(`DiffSingerUtils.cs:66-80`). 주석: 「Frame budgets must use the same cumulative rounding as the training data (round(cumsum(ms) / frame + 0.5))」(`DiffSingerBasePhonemizer.cs:401-402`).

렌더 구간 패딩: 앞 SP 8프레임 · 음소들(프레이즈 안 틈마다 SP) · 뒤 SP 8프레임(`DiffSingerUtils.cs:15-16,87-107`).

| 모델 | 입력 | 만드는 법 | 근거 |
|---|---|---|---|
| dur.linguistic | `tokens` | 프레이즈 음소 → `phonemes.json` ID (맨 앞 SP 포함) | `DiffSingerBasePhonemizer.cs:394-397` |
| | `word_div` | 음표 묶음별 음소 수(맨 앞 SP+선행자음 묶음 포함, 마지막 끝점 제외) | `:398-400` |
| | `word_dur` | 묶음 시작 위치 차이(ms) → 누적 반올림 프레임 | `:403-409` |
| dur | `encoder_out`·`x_masks` | linguistic 출력 그대로 | `:440-455` |
| | `ph_midi` | 음소가 속한 음표 묶음의 `note.tone`(정수 MIDI) | `:449-458` |
| | (`word_div`·`word_dur`) | dur_type=rel 이거나 모델에 입력이 있을 때만. LIEE 는 없음 | `:459-468` |
| | 출력 → 길이 | `ph_dur_pred`(프레임, float)를 음표 경계에 맞게 늘림 | `:488-510` |
| pitch.linguistic | `tokens`·`ph_dur` | 패딩된 구간 음소 → **dspitch 의** phonemes.json ID · 누적 반올림 프레임 | `DiffSingerPitch.cs:124-146` |
| pitch | `note_midi`(float) | 앞 패딩 음(rest) + 음표들(틈은 rest 음 삽입) + 뒤 패딩 음. `adjustedTone` 사용. rest 묶음은 가까운 비-rest 음 높이로 채움(가운데에서 반 나눔), 전부 rest 면 60 | `:179-252` |
| | `note_rest`(bool) | 음표에 겹치는 음소가 없거나 전부 SP/AP/자음이면 rest. `+` 음은 앞 상태를 따름 | `:207-218` |
| | `note_dur`(int64) | 음표 ms → 누적 반올림 → `FitDurationSum` 으로 총 프레임에 맞춤(마지막에서 차이 보정) | `:254-257` · `DiffSingerUtils.cs:177-198` |
| | `pitch` | 전 프레임 60 (부분 다시 뽑기 때만 기존 곡선) | `:258-266` |
| | `retake` | 전 프레임 true | `:259` |
| | `expr` | PEXP 곡선/100 을 [0,1] 로, 없으면 1 | `:292-305` |
| | `steps` | 기본 10. continuous 면 `steps`, 아니면 `speedup`. 1 미만이고 `depth` 입력 있으면 얕은 깊이 | `:284-289,351-393` · `Util/Preferences.cs:198` |
| | 출력 | `pitch_pred` = 프레임별 MIDI 반음(float) | `:322-342` |
| variance.linguistic | `tokens`·`ph_dur` | pitch 와 같은 방식, dsvariance 의 phonemes.json | `DiffSingerVariance.cs:137-160` |
| variance | `pitch` | 사용자 피치 곡선(cent)×0.01 + toneShift → **반음 단위** | `:188-192` |
| | `energy`·`breathiness`·`voicing`·`tension` | 0 으로 채움 | `:209-232` |
| | `retake` | (1, T, 예측 개수=4) 전부 true | `:234-243` |
| | `steps` | 기본 20 | `:244-256` · `Preferences.cs:197` |
| acoustic | `tokens`·`durations` | 패딩 구간 음소 ID · 누적 반올림 프레임 | `DiffSingerRenderer.cs:255-261` |
| | `f0` | 피치 곡선(cent) → Hz (`ToneToFreq(x*0.01)`). 곡선 샘플링은 5 tick 간격 선형 보간 | `:262-264` · `DiffSingerUtils.cs:200-225` |
| | (`f0` 이동) | vocoder 가 `pitch_controllable` 이면 toneShift 를 곱한 f0. LIEE 는 false → 원래 f0 | `:265-284` |
| | `steps` | continuous 이므로 `steps`(기본 20). `depth` 는 use_variable_depth=true 일 때만 | `:286-311` · `Preferences.cs:196` |
| | `languages` | use_lang_id 일 때만(LIEE 아님) | `:313-321` |
| | `spk_embed` | speakers 있을 때만(LIEE 아님). (1,T,hidden) 프레임별, voice color 곡선 가중 혼합·합 1 초과 시 정규화 | `:323-327` · `DiffSingerSpeakerEmbedManager.cs:103-139` |
| | `gender` | GENC 곡선 → 반음 shift 를 range 로 스케일, 곡선 없으면 0 | `:330-341` |
| | `velocity` | VELC → 2^((x−100)/100), 없으면 1 | `:346-360` |
| | `tension` | variance 예측을 acoustic 프레임에 맞게 리샘플 + 사용자 delta(TENC/20), [-10,10] 클램프 | `:446-465` · `DiffSingerUtils.cs:18-40,265-293` |
| vocoder | `mel`·`f0` | acoustic `mel`(mel_base 다르면 변환) + **원래 f0**(이동 전) | `:482-507` |
| | 출력 | `waveform` (1, n) 검사 후, sample_rate≠44100 이면 44100 으로 리샘플 | `:522-533` |

steps/speedup(continuous 아님): `speedup = 1000/steps` 이하 중 1000 의 약수 최댓값(`DiffSingerRenderer.cs:302-308`). LIEE 는 continuous 라 해당 없음.

---

## Q8. 파이썬 쪽 사정

### (a) 휠

uv venv 로 버전마다 `onnxruntime music21 numpy pyyaml soundfile` 를 깔고 import 해 본 실측:

```
== py3.14 → 3.14.2 ort 1.32.0 m21 10.5.2 np 2.5.5
== py3.13 → 3.13.11 ort 1.32.0 m21 10.5.2 np 2.5.5
== py3.12 → 3.12.11 ort 1.32.0 m21 10.5.2 np 2.5.5
== py3.11 → 3.11.15 ort 1.32.0 m21 10.5.2 np 2.4.6
```

**3.14 에도 onnxruntime 휠이 있다**(1.32.0, macOS arm64). Q4·Q10 의 모든 추론을 3.14 venv 로 돌렸다. 역할 문서 tools.md 의 「3.14 는 휠이 없을 수 있다」는 지금은 해당 없음.

### (b) 섬집아기 악보(music21 10.5.2, `scripts/score.py`)

```
warnings: []
parts 1
measures 76 numbers 1 .. 76
 time sig m 1 3/4
 key sig m 1 -1 F major
 key sig m 37 1 G major
 tempo None quarter offset(measure) 1 None      ← MetronomeMark.number 가 None
notes 132 rests 22
notes with lyric 107
notes with >1 lyric line 0
tie objects 30 starts 15 stops 15 continue 0
slurs 10
notes without lyric 25
total quarterLength 228.0
seconds (via metronome): 171.0
pitch range midi 60 76 C4 E5
```

- 마디 76 · 3/4 (1마디에서만) · 조표: 1마디 F장조(♭1), 37마디 G장조(♯1)
- 템포: XML 은 `<words>Andantino</words><sound tempo="80"/>` 뿐. music21 은 이것을 `MetronomeMark Quarter=80 (playback only)` 로 읽어 **`.number` 는 None, `.numberSounding` 은 80** 이다(Q9).
- 가사 붙은 음 107(원안과 일치) · 붙임줄 15쌍 · 슬러 10개(모두 멜리스마 2음: 10·18·30·31~32·34·42·50·63~64·66·74마디) · 가사 없는 음 25(=붙임줄 끝 15 + 슬러 둘째 음 10)
- `<divisions>1</divisions>` — 4분음표보다 짧은 음이 없다.
- 전체 길이 228 4분음표 = 171.0 s (쉼표 포함). 마지막 가사 음 끝은 그보다 앞(Q10 full.wav 168.84 s).
- 읽기 오류·경고 없음.
- 가사 전체: 엄마가섬그늘에굴따러가면아기는혼자남아집을보다가바다가불러주는자장노래에팔베고스르르잠이듭니다아기는곤히잠을자고있지만갈매기울음소리맘이설레어다못찬굴바구니머리에이고엄마는모랫길을달려옵니다엄마는모랫길을달려옵니다

### (c) 공개 참고 구현

| 이름 | URL | 마지막 갱신 | 쓸 만한지(한 줄) |
|---|---|---|---|
| openvpi/DiffSinger (공식) | https://github.com/openvpi/DiffSinger | push 2026-11-03 · `deployment/` 마지막 커밋 2026-10-31 · Apache-2.0 | `scripts/infer.py` 는 **PyTorch 체크포인트**로 `.ds` 를 추론, `deployment/exporters` 는 ONNX 로 **내보내기** 쪽. onnxruntime 추론 코드가 아님. `.ds` 형식·변수 정의 참고용 |
| openvpi/DiffSingerMiniEngine (공식 조직) | https://github.com/openvpi/DiffSingerMiniEngine | push 2024-04-05 · **archived** · AGPL-3.0 | onnxruntime 만 쓰는 최소 엔진이나 README 상 「MIDI-less mode」·옛 rhythmizer 기준. 현재 dsdur/dspitch/dsvariance 분리 구조와 다름 |
| bingcheng1998/diffsinger_utau (비공식) | https://github.com/bingcheng1998/diffsinger_utau | push 2026-08-23 · MIT · PyPI `diffsinger-utau` | README: OpenUtau 보이스뱅크 호환, dur→pitch→variance→acoustic→vocoder 전 과정. 단 의존성에 **torch·librosa·scipy·pypinyin** 포함(pyproject). 코드 내용은 열어 보지 않음 |
| erz0r/warble (비공식) | https://github.com/erz0r/warble | push 2026-10-19 · 라이선스 NOASSERTION | 「diffsinger + utau」 합성기라는 설명만 확인. 내용은 **확인 못 함** |
| diffscope/dsinfer (비공식, C++) | https://github.com/diffscope/dsinfer | push 2025-04-11 | C++ 저수준 추론 라이브러리. 파이썬 아님 |
| hrukalive/openutau-remote-inference (비공식) | https://github.com/hrukalive/openutau-remote-inference | push 2024-04-12 | OpenUtau 추론 요청을 받는 FastAPI 서버. 내용 확인 못 함 |

---

## Q9. 함정 목록

1. **보코더 이름이 가리키는 파일과 실제로 쓰이는 파일이 다르다.** 루트 dsconfig `vocoder: pc_nsf_hifigan_44.1k_hop512_128bin_2025.02` 인데 OpenUtau 는 `dsvocoder/vocoder.yaml` 이 있으면 그것을 먼저 쓴다(`DiffSingerSinger.cs:208-210`) → `name: mm_finetune`, `model: nsf_hifigan.onnx`. `pc_nsf_hifigan_...onnx` 는 같은 폴더에 있지만 어떤 yaml 도 가리키지 않는다. 둘 다 입출력이 같고 둘 다 돌았다(Q4).
2. **pitch 모델의 토큰표가 다르다.** `dspitch/mm_ap_2.8_a.phonemes.json` 은 음소→**11개 묶음 ID**(모음 전부=1, AP=2, 무성 파열음=3, ..., SP=8, ..., r=11). 나머지 셋은 음소별 72개 ID. 같은 음소열이라도 모델마다 다른 표로 토큰화해야 한다.
3. **언어 ID·화자 embed 가 없다.** 원안의 「일반적인 구조」(speakers/embed, 언어 접두사)는 LIEE 에 해당 없음. 음소에 `ko/` 접두사도 없다(Q5).
4. acoustic 입력이 원안의 일반 구조와 다르다: `speedup`·`depth` 없음, 대신 `steps`(스칼라) · `tension` · `gender` · `velocity` 가 필수. energy/breathiness/voicing 은 variance 가 예측하지만 acoustic 이 받지 않는다(`use_*_embed: false`).
5. `steps` ONNX shape 는 스칼라 `[]`, OpenUtau 는 `[1]` 로 넣는다. onnxruntime 1.32 는 둘 다 받았다.
6. **변동 결과가 사전에 없는 음절이 된다.** 사전은 KS X 1001 2,350 음절만 있다. 곡 전체 실행에서 4건: 있→읻(42마디), 못→몯(53마디), 랫→랟(62·70마디). 원래 음절(있·못·랫)은 사전에 **있다**. 사전 쪽이 받침 소리를 이미 적어 둔 항목(예: 갓 → `g a t`)도 있어 변동 + 사전이 이중으로 적용되는 셈이다. OpenUtau EX3 에서는 이런 음절이 「Unrecognized phoneme」 예외가 될 것으로 보이나(`MachineLearningPhonemizer.cs:62-68`), OpenUtau 를 직접 돌려 확인하지는 **못 했다**.
7. 사전의 받침 표기가 일관되지 않다: ㅅ 받침이 d0 162 · t 36, ㅆ 받침이 d0 44 · dZ 40 · t 22(Q5 표).
8. 사전이 ㅗ=ㅓ=`A`, ㅜ=ㅡ=`O`, ㅐ=ㅔ=`e` 로 묶는다. 72개 음소에 `o`·`u` 가 있는데도 한국어 항목은 안 쓴다.
9. `KoreanPhonemizerUtil.cs:594` 「ㄹ비음화」 조건 `nextFirstConsonant.Equals("ㄹ") && nasalSounds.Contains(nextFirstConsonant)` 는 nasalSounds 에 ㄹ 이 없어서 **절대 참이 되지 않는다**(죽은 규칙). 옮길 때 그대로 옮길지 고칠지가 갈린다.
10. EX3 한국어 phonemizer 는 SetUp 에서 ProcessPart 를 두 번 돈다(원래 가사로 한 번, 바뀐 가사로 한 번). 결과는 두 번째 것으로 덮인다(`MachineLearningPhonemizer.cs:20-60` · `DiffSingerKoreanPhonemizer.cs:15-37`). 파이썬으로 옮길 땐 한 번이면 된다.
11. 「DIFFS KO」 표시 이름이 둘이다(Q6 표). LIEE README 가 권하는 것은 G2P 쪽(Cardroid6, 음운 변동 없음)이고 원안은 EX3 쪽이다.
12. music21 템포: `<sound tempo>` 만 있는 악보는 `MetronomeMark.number` 가 None, `.numberSounding` 이 80(Q8b).
13. 붙임줄이 음표 둘로 들어온다. OpenUtau 에는 붙임줄 개념이 없어 한 음으로 합쳐 넣어야 한다. 슬러 둘째 음은 가사가 없어 「+」 로 바꿔야 OpenUtau 방식과 같아진다. 붙임줄 끝도 가사가 없으므로 둘을 구분해야 한다(`tie.type` 으로 구분).
14. 쉼표가 있으면 OpenUtau 는 프레이즈를 끊고, 끊긴 이웃 사이엔 음운 변동도 안 한다(「에」/「굴」). 원안의 「쉼표는 SP」 는 OpenUtau 기본 동작(프레이즈 분리)과 다르다 — 렌더러가 SP 를 넣는 건 합쳐진 프레이즈 안의 틈뿐이다(`DiffSingerUtils.cs:90-96`).
15. dur 의 `ph_midi` 는 int64(`note.tone`), pitch 의 `note_midi` 는 float(`adjustedTone`). 이조(`--transpose`) 시 둘 다 바꿔야 한다.
16. variance 의 `pitch` 입력은 **반음**, acoustic·vocoder 의 `f0` 는 **Hz**. pitch 모델 출력은 반음이다.
17. OpenUtau 저장소가 `stakira/OpenUtau` → `openutau/OpenUtau` 로 옮겨졌다(GitHub API 가 새 이름을 돌려줌). 원안 링크는 redirect 로 아직 동작.
18. 보코더 라이선스(CC BY-NC-SA 4.0)가 LIEE 약관과 별개다(Q1).
19. 원안의 보이스뱅크 위치는 `./voicebanks/<이름>/` 이지만 zip 이 두 겹이고 안쪽 폴더명에 공백·괄호가 있다(`Diffsinger LIEE Immortal Idol (JubiLIEE 2025)`).

---

## Q10. 실제 합성 시험

추가 지시 2 범위. 스크립트: **`/private/tmp/claude-501/-Users-kknaks-orca-workspaces-kknaks-profile-------/4fd4957d-c64a-4d83-ae85-5e144ce2d504/scratchpad/scripts/synth.py`** (일회용, 제품 코드 아님 · 파일 안 주석에 대응하는 OpenUtau 파일:줄).

옮긴 것: music21 읽기(붙임줄 합침 · 가사 없는 비붙임줄 음 = `+`) → 프레이즈 분리(쉼표) → 한국어 변동(EX3 `KoreanPhonemizerUtil` 규칙 이식) → `dsdict-ko.yaml` 조회 → ProcessWord 배분 → dur(linguistic+dur) → stretch 정렬 → 렌더 구간(SP 8 + 음소 + SP 8) → **pitch 모델 사용**(`--no-pitch-model` 계단식 경로는 만들었으나 이번엔 안 씀) → variance → acoustic → vocoder `nsf_hifigan.onnx`(vocoder.yaml 쪽) → 프레이즈 wav 를 시작 시각에 더해 하나로. steps: pitch 10 · variance 20 · acoustic 20.

### 명령

```bash
S=/private/tmp/claude-501/-Users-kknaks-orca-workspaces-kknaks-profile-------/4fd4957d-c64a-4d83-ae85-5e144ce2d504/scratchpad
VB=~/.local/share/chorus-sing/voicebanks/LIEE/"Diffsinger LIEE Immortal Idol (JubiLIEE 2025)"
X=reference/2026-11-17-cores/섬집아기_melody.musicxml   # 절대경로로 넘김
$S/venv3.14/bin/python -I $S/scripts/synth.py "$VB" "$X" ~/.local/share/chorus-sing/out/phrase1.wav --measures 5-12 --verbose
$S/venv3.14/bin/python -I $S/scripts/synth.py "$VB" "$X" ~/.local/share/chorus-sing/out/full.wav --verbose
```

### 결과

| 파일 | 길이 | 형식 | 걸린 시간 |
|---|---|---|---|
| `~/.local/share/chorus-sing/out/phrase1.wav` | **17.343 s** | 44100 Hz · mono · PCM_16 · 1,529,688 B | 12.3 s (세션 로딩 0.87 s 포함) |
| `~/.local/share/chorus-sing/out/full.wav` | **168.843 s** | 44100 Hz · mono · PCM_16 · 14,891,988 B | 93.3 s wall (user 459 s · max RSS 1.45 GB) |

phrase1 실행 출력:
```
sessions loaded: 0.87s
phrase 1: m5-7 '엄마가섬그늘에' -> '엄마가섬그느레' | notes 7 phones 15 T=727 start -0.09s wav 8.35s
   phonemes: A m m a g a s A m g O n O r e
   shapes: dur.ling tokens [1, 16] word_div [1, 8] | dur out [1, 16] | pitch note_* [1, 9] pitch_pred [1, 727] | variance out x4 [1, 727] | mel [1, 727, 128] | wav [1, 372224]
phrase 2: m9-11 '굴따러가면' -> '굴따러가면' | notes 6 phones 14 T=731 start 8.86s wav 8.49s
   phonemes: g O r cl d0 a r A g a m j A n
   shapes: dur.ling tokens [1, 15] word_div [1, 6] | dur out [1, 15] | pitch note_* [1, 8] pitch_pred [1, 731] | variance out x4 [1, 731] | mel [1, 731, 128] | wav [1, 374272]
stage seconds: {'dl': 0.05, 'd': 0.02, 'pl': 0.03, 'p': 1.48, 'vl': 0.02, 'v': 0.53, 'a': 5.95, 'voc': 3.06}
phrases 2 groups 12 notes 13 | wrote .../out/phrase1.wav 17.34s @ 44100Hz peak 0.607 | total 12.3s
```

full 실행 — 프레이즈 18개, 그룹 107, (붙임줄 합친 뒤) 음 117. 프레이즈별 가사 → 변동 결과 → 음소:
```
 1 m5-7   엄마가섬그늘에 -> 엄마가섬그느레   A m m a g a s A m g O n O r e                T=727
 2 m9-11  굴따러가면     -> 굴따러가면       g O r cl d0 a r A g a m j A n               T=731
 3 m13-15 아기는혼자남아 -> 아기느논자나마   a g i n O n A n jh a n a m a                T=727
 4 m17-19 집을보다가     -> 지블보다가       jh i b O r b A d0 a g a                     T=737
 5 m21-23 바다가불러주는 -> 바다가불러주는   b a d0 a g a b O r r A jh O n O n           T=733
 6 m25-27 자장노래에     -> 자장노래에       jh a jh a ng n A r e e                      T=742
 7 m29-32 팔베고스르르   -> 팔베고스르르     p a r b e g A s O r O r O                   T=730
 8 m33-35 잠이듭니다     -> 자미듬니다       jh a m i d0 O m n i d0 a                    T=735
 9 m37-39 아기는곤히잠을 -> 아기능고니자믈   a g i n O ng g A n i jh a m O r             T=727
10 m41-43 자고있지만     -> 자고읻찌만       jh a g A SP ch i m a n                      T=737
11 m45-47 갈매기울음소리 -> 갈매기우름소리   g a r m e g i O r O m s A r i               T=731
12 m49-51 맘이설레어     -> 마미설레어       m a m i s A r r e A                         T=740
13 m53-55 다못찬굴바구니 -> 다몯창굴바구니   d0 a SP ch a ng g O r b a g O n i           T=732
14 m57-59 머리에이고     -> 머리에이고       m A r i e i g A                             T=737
15 m61-64 엄마는모랫길을 -> 엄마는모랟끼를   A m m a n O n m A SP cl g i r O r           T=727
16 m65-67 달려옵니다     -> 달려옴니다       d0 a r r j A A m n i d0 a                   T=731
17 m69-71 엄마는모랫길을 -> 엄마는모랟끼를   A m m a n O n m A SP cl g i r O r           T=727
18 m73-75 달려옵니다     -> 달려옴니다       d0 a r r j A A m n i d0 a                   T=601
WARN no dict entry for 있->읻 (m42), using SP
WARN no dict entry for 못->몯 (m53), using SP
WARN no dict entry for 랫->랟 (m62), using SP
WARN no dict entry for 랫->랟 (m70), using SP
stage seconds: {'dl': 0.08, 'd': 0.04, 'pl': 0.09, 'p': 11.46, 'vl': 0.04, 'v': 4.4, 'a': 50.39, 'voc': 25.73}
phrases 18 groups 107 notes 117 | wrote .../out/full.wav 168.84s @ 44100Hz peak 0.762 | total 93.3s
```
(프레이즈마다 단계별 shape 는 phrase1 과 같은 형태로 `--verbose` 출력에 있다. 원문 로그: scratchpad `full.txt` · `phrase1.txt`.)

### 막힌 곳과 우회

- **사전에 없는 음절 4건**(Q9-6): 그 음절 자리에 `SP` 를 넣어 끝까지 갔다. 즉 「있」·「못」·「랫」(×2) 은 소리가 아니라 무음으로 들어갔다. 원안의 「가장 가까운 음소로 대체」는 구현하지 않았다.
- phrase1.wav 는 5마디 첫 음을 0 s 로 잡아서, 그 앞에 놓이는 앞 패딩(SP 8프레임 = 0.09 s)이 잘렸다. full.wav 는 악보 0 s 기준이라 잘리지 않는다.
- full.wav 가 171 s 가 아니라 168.84 s 인 것: 파일 끝을 마지막 음 끝 + 뒤 패딩으로 잘랐다(76마디 끝 쉼표 부분 제외).
- 프레이즈를 겹치지 않게 더하기만 했다(크로스페이드 없음). OpenUtau 의 `Renderers.ApplyDynamics`(`DiffSingerRenderer.cs:146`) 는 옮기지 않았다.
- pitch 모델은 막히지 않았다 — 계단식 f0 경로는 쓰지 않았다.
- 소리 평가는 하지 않았다(코디·사용자 몫).

---

## 정할 것

1. **LIEE 약관 — 우리 PoC 에 걸리는 세 조항(원문).** 사용 여부는 사용자가 정한다.
   - (가) 「Please contact the Creator if you would like to port LIEE to another singing synthesizer program.」 — Google Doc 2026-11-11판 【 Voice Usage Terms 】 · 번들 PDF 2025-08-12판 p.2.
     걸리는 지점: 우리는 OpenUtau 가 아닌 자체 파이썬 엔진으로 LIEE 를 돌린다.
   - (나) 「You cannot use LIEE in AI-generated music and other generative AI contexts.」 — Google Doc 2026-11-11판 【 Voice Usage Terms 】 · 번들 PDF 2025-08-12판 p.2.
     걸리는 지점: 이 PoC 는 사람이 옮긴 악보·가사를 DiffSinger(신경망 모델)로 자동 합성해 노래 wav 를 만든다.
   - (다) 「You cannot host LIEE's raw data or Database on online services, including AI singing services monetized via subscription to offset LLM subscriptions and token costs, without prior permission. If the service is to be monetized, permission to host in writing and discussion regarding revenue share must be discussed with the Creator beforehand. Permission to host must be shown on services in a clear, easy-to-access manner.」 — Google Doc 2026-11-10 추가(번들 PDF 에는 없음).
     걸리는 지점: 엔진을 서버·서비스로 띄우면 해당된다. 지금 PoC 는 로컬.
   - (덧) 「You cannot use the raw data or exported audio files of the Database as an input for AI-based voice-changers and instruments (such as Diff-SVC or RVC), automated voice service, sample pack or similar.」 — 같은 절.
     걸리는 지점: 「automated voice service」 문구. 크레딧 「LIEE」 표기 의무와 보코더 CC BY-NC-SA 4.0 도 함께 볼 것.
2. **한국어 phonemizer 기준**: EX3(`DiffSingerKoreanPhonemizer`, 음운 변동 있음 — 원안) vs Cardroid6(`DiffSingerKoreanG2PPhonemizer`, 사전 조회만 — LIEE README 권장). Q10 은 EX3 을 옮겼다.
3. **변동 결과가 사전에 없을 때**(읻·몯·랟): 원래 음절로 되돌림 / 받침만 바꿔 가까운 음절 / 자모 규칙으로 직접 음소 생성 / SP 처리 중 무엇으로.
4. `KoreanPhonemizerUtil.cs:594` 죽은 규칙을 그대로 옮길지(동작 일치) 고칠지.
5. **보코더**: OpenUtau 가 실제로 쓰는 `nsf_hifigan.onnx`(mm_finetune) vs dsconfig 이름이 가리키는 `pc_nsf_hifigan_...2025.02.onnx`. 둘 다 돈다.
6. **python 버전 고정**: 3.14 에서도 휠·추론이 됐다(Q8a). 고정할 버전.
7. **pitch 모델 기본값**: Q10 은 pitch 모델을 썼다. `--no-pitch-model`(계단식) 을 기본/옵션 중 무엇으로.
8. **steps 기본값**: OpenUtau 기본(acoustic 20 · variance 20 · pitch 10)을 따를지. 곡 전체 CPU 93 s(그중 acoustic 50 s · vocoder 26 s).
9. **쉼표 처리**: OpenUtau 처럼 쉼표에서 프레이즈를 끊을지(Q10 방식, 이웃 변동도 끊김) vs 원안처럼 SP 로 넣고 이어서 합성할지.
10. **variance 곡선 중 acoustic 에 안 들어가는 것**(energy/breathiness/voicing): 계산을 생략할지. LIEE acoustic 은 tension 만 받는다.
11. 곡선 입력(`gender`·`velocity`·`expr`) 을 CLI 옵션으로 열지, 기본값(0·1·1) 고정할지.
12. 비교용으로 TIGER·Nishiren 을 받아 볼지 — 이번엔 받지 않았다(사용자 결정 LIEE 만).
13. 원안 완료 기준 「길이 ≈ 171 s」 의 기준점: 악보 전체(쉼표 포함 171.0 s) vs 마지막 음 끝(168.8 s).
