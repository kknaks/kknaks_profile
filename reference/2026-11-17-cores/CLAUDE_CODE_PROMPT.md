# 프로젝트: 악보(MusicXML) → 한국어 노래 음성(wav) 파이썬 엔진

## 목표
MusicXML 악보(음표 + 한글 가사)를 입력받아 **DiffSinger ONNX 보이스뱅크**로 노래 음성 wav를 만드는 파이썬 CLI/라이브러리를 만든다.
OpenUtau 같은 GUI 없이 `onnxruntime`만으로 동작해야 한다.

```bash
python -m sing render 섬집아기_melody.musicxml --voicebank ./voicebanks/LIEE --out out.wav
```

## 입력 자료 (함께 제공)
- `섬집아기_melody.musicxml`: '섬집 아기' 합창 편곡 악보(PDF)에서 멜로디 한 줄만 직접 옮겨 적은 파일
  - 76마디, 3/4박자, Andantino ♩=80
  - 1~4마디는 전주(쉼표), 5~36마디는 F장조(조표 플랫 1개), 37~76마디는 G장조(조표 샤프 1개)
  - 가사는 한 음에 한 음절씩 `<lyric>`으로 들어 있고, 음절 수는 107개
  - 같은 음을 이어 부르는 붙임줄은 `<tie>`, 한 음절을 여러 음으로 부르는 부분(멜리스마)은 `<slur>`로 표시. 뒤따르는 음에는 가사가 없음
  - 사람이 손으로 옮긴 것이라 틀린 음이 있을 수 있음 (원본 PDF와 대조 필요)
- 원본 PDF 악보: 혼성 4부 + 피아노. 자동 악보 인식(oemer)은 성부가 섞이고 가사를 못 읽어서 쓰지 않음

## 보이스뱅크
한국어를 지원하는 DiffSinger 보이스뱅크를 `./voicebanks/<이름>/`에 압축 풀어 둔다. 직접 받아서 넣을 것.

| 후보 | 한국어 지원 | 비고 |
|---|---|---|
| [LIEE : Immortal Idol](https://github.com/julieraptor/DIFFSINGER-LIEE-Immortal-Idol/releases) | 한국어 녹음 데이터 있음(비원어민) | 최적 음역 C3~G5. **1순위** |
| [TIGER](https://github.com/spicytigermeat/tiger_diffsinger/releases) | 다른 언어 데이터로 흉내(XLS) | CC BY-NC-ND, 비상업만 |
| [Nishiren](https://github.com/Gardanana/Nishiren-AI-Diffsinger/releases) | 다른 언어 데이터로 흉내(XLS) | |

각 보이스뱅크의 이용 약관(TOS)을 확인할 것.

보이스뱅크의 일반적인 구조는 OpenUtau DiffSinger 형식을 따른다:
```
character.yaml / dsconfig.yaml   # acoustic 모델 경로, 음소 목록, 화자/embed, 보코더 이름, hop_size, sample_rate 등
dsdur/    (dsconfig.yaml, dsdict*.yaml, linguistic.onnx, dur.onnx)   # 음소 길이 모델
dspitch/  (dsconfig.yaml, linguistic.onnx, pitch.onnx)               # 음정 곡선 모델
dsvariance/ (선택: energy, breathiness, tension 등)
*.onnx    # acoustic 모델
dsvocoder/ 또는 별도 보코더 (nsf_hifigan .onnx + vocoder.yaml)
```
**먼저 실제 보이스뱅크 폴더를 열어 구조와 각 ONNX 모델의 입력/출력 이름·shape를 확인하고 나서 구현할 것.** (`onnxruntime.InferenceSession(...).get_inputs()`)
참고 구현: OpenUtau 소스 `OpenUtau.Core/DiffSinger/` (DiffSingerRenderer, DiffSingerVariance, DiffSingerPitch, DiffSingerBasePhonemizer, DiffSingerKoreanPhonemizer). C# 구현을 파이썬으로 옮긴다고 생각하면 됨.

## 처리 순서
1. **악보 읽기** (`music21`)
   - 음, 길이(초 단위, 템포 반영), 가사, 붙임줄, 멜리스마 정리
   - 붙임줄로 이어진 음은 하나로 합침. 멜리스마는 앞 음절을 이어 부르는 음으로 처리(OpenUtau의 `+` 개념)
   - 쉼표는 `SP`(무음), 시작과 끝은 `AP`/`SP` 처리
2. **한글 → 음소 변환**
   - 보이스뱅크의 `dsdict*.yaml`(한국어용) 음소 체계를 따른다
   - 음절을 초성/중성/종성으로 분해하고, 연음 같은 기본 발음 규칙은 OpenUtau `DiffSingerKoreanPhonemizer` 로직 참고
   - 사전에 없는 음소가 나오면 경고를 출력하고 가장 가까운 음소로 대체
3. **음소 길이 예측** (dsdur): 음표 길이 안에서 자음/모음 길이 배분
4. **음정 곡선 생성** (dspitch): 프레임 단위 f0 곡선. 옵션으로 끄면 음표 높이 그대로 쓰는 계단식 곡선 + 간단한 포르타멘토
5. **variance** (있으면): energy, breathiness 등
6. **acoustic 모델**: 음소, 길이, f0 → mel
7. **보코더** (NSF-HiFiGAN): mel + f0 → wav
8. 결과를 `out.wav`로 저장 (보이스뱅크의 sample_rate, 보통 44100Hz)

## 요구사항
- Python 3.10+, 의존성: `onnxruntime`, `music21`, `numpy`, `pyyaml`, `soundfile` (GPU는 선택)
- 모듈 구조 예시: `score.py`(악보 읽기), `phonemize_ko.py`, `voicebank.py`(설정/모델 로딩), `pipeline.py`, `cli.py`
- CLI 옵션: `--voicebank`, `--out`, `--speaker`(여러 화자/보이스모드), `--transpose`(반음 단위), `--tempo`(덮어쓰기), `--no-pitch-model`, `--steps`(diffusion 단계 수)
- 중간 결과를 `.ds`(DiffSinger 스크립트 JSON)로 내보내는 옵션 `--dump-ds`: OpenUtau/DiffSinger 공식 추론과 비교 디버깅용
- 긴 곡은 쉼표 기준으로 구간을 나눠 합성한 뒤 이어 붙임 (메모리 절약, 구간 경계 크로스페이드)

## 완료 기준
- [ ] `섬집아기_melody.musicxml`로 wav가 생성되고, 길이가 악보 길이(76마디 × 3박 ÷ 80bpm ≈ 171초)와 대략 맞음
- [ ] 가사가 알아들을 수 있게 들림 (특히 "엄마가 섬그늘에 굴따러 가면")
- [ ] F장조 → G장조 조바꿈 구간 음정이 맞음
- [ ] 사전에 없는 음절, 빈 가사, 아주 짧은 음에서 죽지 않음
- [ ] 짧은 테스트 악보(4마디)로 단위 테스트, README에 설치/사용법 정리

## 이후 (선택)
- 알토/테너/베이스 파트를 따로 만들어 합성한 뒤 피아노 반주와 믹스
- 원본 PDF → MusicXML 자동 변환 (Audiveris 등). 단, 한글 가사 인식은 수동 보정이 필요함
