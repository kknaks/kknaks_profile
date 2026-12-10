---
type: concept
id: singing-voice-synthesis-pipeline
title: 노래 합성 파이프라인 — 악보에서 wav 까지 모델 여러 개의 사슬
aliases:
  - 노래 합성
  - DiffSinger 파이프라인
  - singing voice synthesis
  - SVS
tags:
  - 음성
  - ONNX
  - 보코더
up:
  - 2026-12-10-melody-render
---

# 노래 합성 파이프라인 (Singing Voice Synthesis Pipeline)

악보(음 높이 · 길이 · 가사)를 노래 소리로 바꾸는 일을 **모델 하나가 아니라 여러 개의 사슬**로 푸는 구조다. DiffSinger(OpenUtau 보이스뱅크 형식)가 대표다. 각 모델은 「다음 모델이 받을 곡선」 하나만 만든다. 그래서 단계마다 단위 · 프레임 · 토큰표가 따로 놀고, **그 이음매가 구현의 대부분**이다.

## 정의

| 단계 | 받는 것 | 내는 것 |
| --- | --- | --- |
| 음소 변환 | 가사 음절 | 음소열(사전 조회) |
| 길이(dur) | 음소 · 음표 묶음 · 음 높이 | 음소별 길이(프레임) |
| 음정(pitch) | 음소 길이 · 음표 높이 · rest | 프레임별 음 높이(반음) |
| variance | 음정 곡선 | energy · breathiness · tension 등 곡선 |
| acoustic | 음소 · 길이 · f0(Hz) · 곡선 | mel 스펙트로그램 |
| 보코더 | mel · f0 | 파형(샘플 수 = 프레임 × hop) |

- **프레임이 공통 시간축이다.** 프레임 길이 = `hop_size / sample_rate`(44.1 kHz · hop 512 면 11.61 ms). ms → 프레임은 **누적 합으로 반올림**해 차이를 낸다. 음소마다 따로 반올림하면 합이 음표 길이와 어긋난다.
- **단위가 단계마다 다르다.** 음정 모델 출력과 variance 입력은 반음, acoustic · 보코더의 f0 는 Hz.
- **같은 음소도 모델마다 다른 ID 로 넣는다.** 모델마다 자기 토큰표(`phonemes.json`)가 있다.
- 쉼표에서 프레이즈를 끊어 따로 합성하고 시작 시각에 맞춰 더한다. 길이 · 메모리를 줄이는 대신 끊긴 자리의 음운 변동과 자연스러운 이음이 사라진다.

## 왜 중요한가

「일반적인 구조」 설명은 보이스뱅크마다 틀린다. 화자 embed · 언어 ID 가 있는 뱅크도 있고 없는 뱅크도 있으며, acoustic 이 받는 곡선도 다르다. **설정 파일과 문서보다 `onnxruntime` 의 `get_inputs()` 실측이 정본이다.** 이걸 먼저 하지 않으면 스펙이 입력 이름부터 틀린다.

## 이 레포에서

- **chorus-sing melody-render(2026-11-17)** — LIEE MM2.8 의 ONNX 9개를 실측하자 원안과 네 군데가 달랐다. 화자 embed · 언어 ID · `ko/` 접두사가 없었다. acoustic 은 `tension · gender · velocity · steps` 를 필수로 받았다. 음정 모델만 11묶음 토큰표를 썼다. 보코더는 dsconfig 이름이 아니라 `dsvocoder/vocoder.yaml` 이 가리키는 파일이었다. 실측대로 옮긴 일회용 스크립트로 섬집아기 곡 전체(168.8 s)를 CPU 93 s 에 합성했다. 시간은 acoustic 50 s, 보코더 26 s 순으로 많이 들었다.

## 관련

- [[korean-sound-change-dictionary-gap]] — 사슬의 첫 고리(음소 변환)에서 한국어가 새는 자리.
- [[multimodal-model]] — 텍스트 → 음성 방향. 여기선 그것을 단계별 전용 모델로 쪼갠 형태다.
- [[inference-optimization]] — diffusion steps 를 줄이면 acoustic 시간이 줄고 품질을 대가로 낸다.
