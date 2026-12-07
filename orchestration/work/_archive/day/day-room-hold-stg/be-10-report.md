# be-10 보고 — PR #329 CI taut-check(역할 구조) 고침 · 미커밋

머리 `32561a95` 위에서 고쳤다. 커밋하지 않았다(이름 바꾸기는 `git mv` 라 index 에 rename 이 올라가 있다).

## 원인
- `backend/day/emr/room_hold.py` 는 `taut.toml` 역할 패턴에서 `adapter`(`backend/day/emr/*.py`)였다.
- adapter 는 identifier · adapter · dto · state · enum · configuration · exception · clock · application 만 import 할 수 있다. 그런데 이 파일은 sqlalchemy(DB) · `outbox_persistence` · `sync_tasks`(participant) · `day.models`(model)를 썼다.

## 고침 — 모듈을 participant 역할 이름으로 옮김
- `backend/day/emr/room_hold.py` → **`backend/day/emr/outbox_hold.py`**. `emr/outbox*.py` = participant(priority 50 · `outbox_delivery` · `outbox_persistence` 와 같은 자리)다.
- participant 허용 import = identifier · participant · adapter · model · dto · state · enum · database · configuration · exception · clock · resource · application · connection_factory · provider · dependency. sqlalchemy(`update` · `AsyncSession`) · `outbox_persistence` · `sync_tasks`(`card_room_of` · `is_room_assign`) · `day.models` 가 모두 허용된다.
- 내용은 그대로다(보내기 직전 판정 `hold_blocked` · KOS 다시 읽기 `recheck` · 행 지우기 `drop` · 훅 `on_drop` — 쓰기 큐 보내기의 한 부분이라 outbox 쪽이 맞다).
- 브리프의 「순수 부분만 남기고 DB 부분을 옮김」 대신 이 길을 택했다. 까닭: 순수 판정도 participant 인 `sync_tasks`(`card_room_of` · `is_room_assign`)를 써서, 둘로 나눠도 순수 쪽이 adapter 로 남을 수 없다. 모듈 하나가 기존 관례(`outbox_*` = 보내기 부품)와도 맞는다.
- 부르는 곳(`outbox_delivery` · `emr_sync` · `board_rooms` · `board_room_hold` · 시험 2) import 와 주석(`dtos/emr_writes` · `kos/writes` · `outbox_persistence`)의 `room_hold` → `outbox_hold`. `board_rooms.py` 한 줄이 이름이 길어져 100자를 넘어 감쌌다.

## 검증
| 무엇 | 결과 |
|---|---|
| **taut-audit · taut-check**(`checking.py` 와 같은 명령 · 같은 snapshot(`architecture.sources`) · `--daemon never --no-cache --format json`) | audit exit 0 · check exit 0 · **assurance complete = True · diagnostics 0** · snapshot 에 `emr/outbox_hold.py` 있음 · `emr/room_hold.py` 없음 확인 |
| mypy 저장소 전체 | 862 파일 0 |
| `ruff check backend scripts` · `ruff format --check backend scripts` | 통과 · 905 그대로 |
| board + web + emr + notifications + architecture | **1930 passed** |
| 전체 check.sh | 안 돌림 |

taut 실행 스크립트(scratch): `checking.py` 의 taut 부분만 그대로 옮긴 것 — `scripts.devtools.checking.snapshot` → `taut audit <mirror> --config taut.toml` · `taut check … --daemon never --no-cache --format json` · `assurance.complete` · `diagnostics` 확인.

## 전수 grep
- `\broom_hold\b`(단어 — `board_room_hold` · `test_board_room_hold_*` 는 다른 이름): backend · scripts · docs **0건**.
- `outbox_hold`: emr_writes 2 · kos/writes 1 · outbox_delivery 6 · outbox_persistence 1 · board_room_hold 4 · board_rooms 3 · emr_sync 2 · 시험 2.
- 화면 글자 바뀐 것 없음.

## 앞으로
- 새 모듈을 만들면 taut-check(위 방식)도 돌린다. 1 ~ 9차에서 놓친 까닭 = mypy · ruff · pytest(architecture 의 `test_role_structure` 는 줄 수 · 이름만)만 돌리고 taut 역할 import 검사는 안 돌렸다.
