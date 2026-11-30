# 명동점 상담봇 — 개발자 넘김 묶음 (2026-11-30)

이 폴더(압축본)만 받으면 아래 순서대로 띄울 수 있다. 2026-11-30 이 폴더만으로 새 자리에 띄워 대화 2 턴(묻기 · 담기) · 그림까지 확인했다.

## 들어 있는 것

| 파일 | 무엇 |
|---|---|
| `README.md` | 이 문서 — 띄우는 순서 |
| `consult-bot-guide.md` | 인수인계서 — 레포 위치 · 명동점 KOS 데이터 · 매핑 규칙 · 설정 칸 · HTTP 호출 레퍼런스 |
| `.env` | 실행 설정(허브 stg 주소 · 매핑 경로 · 그림 경로) — **git 제외, 압축본에만** |
| `data/kos/myeongdong-mapping-20261120-v3.json` | 명동점 매핑 JSON(sha256 `d21903f5…`) — **git 제외(병원 가격), 압축본에만** |
| `data/kos/modal-text-661335b6.json` | 시술 모달 효과 · 부작용 문구 — **git 제외, 압축본에만** |

## 필요한 것

- GitHub 권한: `kknaks/clinic_chat` · `MediSolveAIDev/PROCEDURE-HUB`
- Python 3.12 · `uv`
- `claude` CLI 를 **구독 계정으로 로그인**(`claude` 실행 → 로그인). 상담 LLM 은 API 키가 아니라 이 CLI 로 부른다.

## 띄우는 순서

```bash
mkdir consult && cd consult
git clone https://github.com/kknaks/clinic_chat.git
git clone -b release/v1.2.0 https://github.com/MediSolveAIDev/PROCEDURE-HUB.git   # 시술 그림 — clinic_chat 옆에 둔다

# 이 폴더의 .env · data/ 를 clinic_chat 루트에 복사
cp <이 폴더>/.env clinic_chat/.env
cp -R <이 폴더>/data clinic_chat/

cd clinic_chat
uv sync
uv run python -m clinic_chat.consult --port 18222
# → 브라우저 http://127.0.0.1:18222  (새 대화로 이동)
```

- 시험: `uv run pytest tests/` → 630 passed · 3 skipped
- 서버 시작 로그 / 장부에 `hash_mismatch: true` 가 남는 건 알려진 상태다(매핑 JSON 은 허브 gold `661335b6` 기준, stg 는 `8f65957f`) — 그대로 동작한다. 인수인계서 §3-2.
- 대화 기록(장부): `clinic_chat/runs/consult/turns.jsonl`

## 다음에 볼 것

- 호출 방법(HTTP 경로 14 · SSE · 장바구니): 인수인계서 §5
- 한계 · 다음 할 일: 인수인계서 §6 → clinic_chat `docs/consult-handover.md`
- 확인 안 된 것: 매핑 JSON 재생성 스크립트 위치 · 병원에 물은 시술 6 · 제품 8 답변 여부 — 지금은 이 JSON 파일이 정본이다
