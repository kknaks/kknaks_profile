# areas/

## 1. 개요

**정의**
- 지속되는 것이 사는 자리. 내가 누구이고 무엇을 아는가를 담는다.
- 쌓아 두는 것이 아니라 **다음 판단의 근거로 꺼내 쓰는 것**이다.

**특징**
- 지속성 : 시작도 끝도 없다. 계속 남는다.
- 성장성 : 새 출처가 합류할 때마다 두꺼워진다. 새 파일을 만들지 않고 기존 노트를 보강한다.

**구조**

```text
para/areas/
├── personal/     내가 누구인가
│   ├── company/
│   └── summer-star/
└── concept/      내가 무엇을 아는가
    └── cs · back · db · front · ai · infra · design · pm · qa
```

---

## 2. personal/

**무엇**
- 회사와 여름별컴퍼니에서의 내 자리, 그리고 그 변천.

**하위**

| 디렉토리 | 담는 것 |
| --- | --- |
| `company/` | 회사에서의 나 — 조직 · 팀 · 내 역할 |
| `summer-star/` | 여름별컴퍼니에서의 나 — 사업체 운영 · 방향 |

**SoT 는 DB 다.** 여기 md 는 원장이 아니다. 시드 데이터를 넣고 나서 무엇이 md 로 남을지 다시 본다.

**DB 파생 문서**

| 경로 | DB 원천 | 갱신 |
| --- | --- | --- |
| `personal/company/<회사>/<역할>.md` | `career` · `product` · `problem` · `commit` | 매일 KST 08:10 전체 재렌더 |
| `personal/summer-star/profile.md` | `profile` | 매일 KST 08:10 전체 재렌더 |

두 경로의 md 는 손으로 고치지 않는다. 서버의 persona 스케줄이 전문을 덮어쓰며,
수동 재생성이 필요하면 `POST /api/admin/persona/render`도 같은 렌더 경로를 사용한다.

---

## 3. concept/

**무엇**
- 내가 정리한 개념 노트. 아홉 영역으로 나뉜다.

### 3.1 아홉 영역

| 영역 | 담는 것 |
| --- | --- |
| `cs` | 스택 무관한 기초 — 자료구조 · 알고리즘 · 네트워크 · OS, 그리고 소프트웨어 설계 |
| `back` | 서버 — 언어 · 런타임 · 프레임워크 · API, 그리고 코드가 DB 를 다루는 것 |
| `db` | 데이터베이스 자체 — SQL · 모델링 · 엔진 |
| `infra` | 서버 · 빌드 · 배포 · 형상관리 |
| `ai` | 모델 · 에이전트 · 프롬프트 · 평가 |
| `front` | 화면 — 브라우저 · UI 구현 · 클라이언트 |
| `pm` | 제품 · 기획 — 요구 정의 · 우선순위 · 지표 |
| `qa` | 품질 — 테스트 전략 · 검증 · 회귀 |
| `design` | UI/UX — 화면 설계 · 인터랙션 · 디자인 시스템 · 접근성 |

### 3.2 어느 영역인가

| 경계 | 선 |
| --- | --- |
| `cs` ↔ `back` | 개념이 **언어를 바꿔도 남으면** `cs`. 필기가 자바로 쓰여 있다는 것은 근거가 아니다 |
| `db` ↔ `back` | **DB 를 안 바꾸고 프레임워크만 바꿔도 그대로면** `db`. 순수 SQL 과 엔진만 `db` |
| `infra` ↔ `back` | 서버 · 빌드 · 배포 · 형상관리면 `infra` |
| `design` ↔ `front` | 무엇을 어떻게 **보이게 할지**는 `design`, 그걸 **코드로 만드는 것**은 `front` |

`design` 은 UI/UX 뿐이다. 이름에 「패턴」이나 「설계」가 붙어도 화면 얘기가 아니면
`design` 이 아니다. GoF 패턴은 소프트웨어 설계라 `cs` 다.

**두 영역에 걸리면 주 영역 하나에 두고 다른 쪽에서 링크한다.** 사본을 만들지 않는다.

**애매한 것이 나오면 예외를 추가하지 말고 위 기준을 고친다.** 예외 목록을 만들면
기준이 아니라 목록을 외우게 되고, 목록은 늘어나기만 한다.

### 3.3 규약

만드는 순서대로 적는다.

- **먼저 찾는다.** 3.4 맵의 파일명과 내용을 훑는다. 한국어나 약어로 부르는 개념은
  영문 stem 에 안 걸리므로 개념 파일의 `aliases` 를 함께 본다.
  `grep -rn "aliases:" -A6 para/areas/concept/`
- **이미 있으면 새 파일을 만들지 않는다.** `up:` 과 본문 `[[]]` 에 출처를 더하고,
  더해진 내용을 본문에 녹인다. 새 이름으로 불렸다면 `aliases` 에도 더한다.
- **`up:` 이 필수다.** 출처 없는 개념은 성립하지 않는다. 출처가 정말 없다면 그건 개념이 아니다.
- **파일명은 영문 kebab-case 다.** `connection-pool-sizing-formula` 처럼 쓴다.
  한국어 · 대문자 · 날짜를 넣지 않는다. 개념은 시점에 묶이지 않는다.
- **stem 을 바꾸지 않는다.** 링크가 전부 stem 기반이다.
- **다 쓰면 3.4 맵에 한 줄 더한다.**
- **공개 표면에 뜨지 않는다.** DB 에 `concept` 표가 없다. 내가 쓰려고 쌓는 것이다.

양식은 `templates/concept.md`.

### 3.4 맵

**어디에 무엇이 있나.** 개념을 만들면 이 표에 한 줄 더한다.
파일명 칸은 실제 개념 파일로 가는 wikilink다. 같은 이름의 자료와 섞이지 않도록
레포 루트 기준 경로를 쓰고 표시명은 개념 stem으로 둔다.

| 구분 | 영역 | 파일명 | 내용 | 비고 |
| --- | --- | --- | --- | --- |
| 1 | `cs` | [[para/areas/concept/cs/abstract-class\|abstract-class]] | 공통 멤버만 모아 두고 인스턴스는 못 만들게 막아 자식이 완성하게 강제하는 상속 골격 |  |
| 2 | `cs` | [[para/areas/concept/cs/access-modifier\|access-modifier]] | 클래스·멤버를 어디서 쓸 수 있는지 네 등급으로 나눠 캡슐화 경계를 긋는 키워드 |  |
| 3 | `cs` | [[para/areas/concept/cs/anonymous-class\|anonymous-class]] | 클래스 선언과 인스턴스 생성을 한 식으로 합쳐 그 자리에서 한 번만 쓰는 구현을 만드는 문법 |  |
| 4 | `cs` | [[para/areas/concept/cs/ansi-escape-code\|ansi-escape-code]] | 터미널이 글자로 찍지 않고 명령으로 해석하는 제어 문자열. 색과 스타일을 바꾼다 |  |
| 5 | `cs` | [[para/areas/concept/cs/application-layer\|application-layer]] | HTTP·SMTP 처럼 사람이 쓰는 서비스가 사는 네트워크 최상위 층과 프로토콜별 포트 |  |
| 6 | `cs` | [[para/areas/concept/cs/array-copy\|array-copy]] | 크기를 못 바꾸는 배열에서 늘리기·자르기·사본 만들기를 새 배열 반환 하나로 처리하는 방법 |  |
| 7 | `cs` | [[para/areas/concept/cs/array-element-removal\|array-element-removal]] | 고정 크기 배열의 중간 요소를 뒤를 당기고 개수를 줄이고 끝칸을 비우는 세 단계로 지우는 것 |  |
| 8 | `cs` | [[para/areas/concept/cs/array\|array]] | 같은 타입 메모리를 연속으로 확보해 이름 하나와 인덱스로 다루는 첫 묶음 도구 |  |
| 9 | `cs` | [[para/areas/concept/cs/async-io\|async-io]] | 워커가 응답을 기다리는 동안에도 붙들려 있는지 여부. 붙들리면 워커 수가 동시 처리 상한이 된다 |  |
| 10 | `cs` | [[para/areas/concept/cs/bit-shift\|bit-shift]] | 비트를 좌우로 옮기는 연산자. 한 칸이 2를 곱하거나 나누는 것과 같다 |  |
| 11 | `cs` | [[para/areas/concept/cs/bitwise-operator\|bitwise-operator]] | 두 값을 비트 자리마다 독립적으로 맞대어 AND·OR·XOR·NOT 하는 연산자 |  |
| 12 | `cs` | [[para/areas/concept/cs/breadth-first-search\|breadth-first-search]] | 가까운 것부터 한 겹씩 넓혀 가는 큐 기반 탐색. 처음 닿은 순간이 최단 거리다 |  |
| 13 | `cs` | [[para/areas/concept/cs/break-continue\|break-continue]] | 반복을 끝내거나 이번 회차만 건너뛰는 두 문장과 그 대상을 바깥 반복문으로 옮기는 라벨 |  |
| 14 | `cs` | [[para/areas/concept/cs/brute-force\|brute-force]] | 가능한 경우를 빠짐없이 다 해 보는 것. 상한이 작으면 이걸로 끝나는 기본값 |  |
| 15 | `cs` | [[para/areas/concept/cs/caching\|caching]] | 자주 읽는 데이터를 고속 저장소에 복사해 두고 원본 대신 거기서 꺼내 응답을 앞당기는 것 |  |
| 16 | `cs` | [[para/areas/concept/cs/call-by-value\|call-by-value]] | 호출 시 인수의 값이 복사되어 넘어가는 방식. 레퍼런스면 주소가 복사된다 |  |
| 17 | `cs` | [[para/areas/concept/cs/character-encoding\|character-encoding]] | 글자를 바이트로 바꾸는 규칙. 쓴 쪽과 읽는 쪽이 같아야 안 깨진다 |  |
| 18 | `cs` | [[para/areas/concept/cs/class\|class]] | 메서드를 묶고 새 데이터 타입을 정의하는 객체지향의 기본 단위 |  |
| 19 | `cs` | [[para/areas/concept/cs/cli\|cli]] | 글자로 한 줄씩 명령을 입력해 컴퓨터를 부리는 방식. GUI와 대비된다 |  |
| 20 | `cs` | [[para/areas/concept/cs/client-server-model\|client-server-model]] | 요청하는 쪽과 응답하는 쪽으로 나뉘어 통신해야 도는 애플리케이션 구조 |  |
| 21 | `cs` | [[para/areas/concept/cs/cohesion\|cohesion]] | 데이터에 대한 판단과 조작을 그 데이터를 가진 클래스 안에 두는 정도 |  |
| 22 | `cs` | [[para/areas/concept/cs/command-line-arguments\|command-line-arguments]] | 실행 명령 뒤에 붙여 프로그램 밖에서 넘겨 주는 값 |  |
| 23 | `cs` | [[para/areas/concept/cs/command-loop\|command-loop]] | 입력을 받아 해석·분기하고 다시 프롬프트로 돌아오는 대화형 실행 구조 |  |
| 24 | `cs` | [[para/areas/concept/cs/command-pattern\|command-pattern]] | 할 일 하나를 객체로 만들어 실행을 값처럼 담고 바꿔 끼우는 패턴 |  |
| 25 | `cs` | [[para/areas/concept/cs/comment\|comment]] | 컴파일 때 무시되는 설명문. 여러 줄·한 줄 문법과 javadoc의 갈래 |  |
| 26 | `cs` | [[para/areas/concept/cs/compilation\|compilation]] | 사람이 쓴 소스를 기계가 실행할 수 있는 코드로 변환하는 단계 |  |
| 27 | `cs` | [[para/areas/concept/cs/composite-pattern\|composite-pattern]] | 하나와 여럿에 같은 타입을 주어 트리의 깊이를 부르는 쪽에서 지우는 패턴 |  |
| 28 | `cs` | [[para/areas/concept/cs/computer-network\|computer-network]] | 여러 컴퓨터를 회선으로 이어 데이터를 주고받게 한 것. LAN과 WAN |  |
| 29 | `cs` | [[para/areas/concept/cs/conditional-flattening\|conditional-flattening]] | 중첩 if를 가드절·조기 반환으로 펴서 읽을 때 쌓을 층을 없애기 |  |
| 30 | `cs` | [[para/areas/concept/cs/constructor\|constructor]] | new 될 때 실행되어 인스턴스의 초기 상태를 갖춰 주는 것 |  |
| 31 | `cs` | [[para/areas/concept/cs/cookie\|cookie]] | 서버가 헤더로 브라우저에 맡기고 다음 요청에 되돌려받는 상태 조각 |  |
| 32 | `cs` | [[para/areas/concept/cs/coupling\|coupling]] | 한 코드가 다른 코드에 대해 알아야 하는 것의 양. 변경 전파의 크기 |  |
| 33 | `cs` | [[para/areas/concept/cs/crud\|crud]] | 데이터 한 종류를 다루면 반드시 생기는 등록·조회·변경·삭제 연산 묶음 |  |
| 34 | `cs` | [[para/areas/concept/cs/csv\|csv]] | 값 사이에 약속한 구분자를 끼워 경계를 표시하는 텍스트 데이터 형식 |  |
| 35 | `cs` | [[para/areas/concept/cs/dao-pattern\|dao-pattern]] | 저장소에 닿는 코드를 한 층에 모아 부르는 쪽에 SQL을 감추는 패턴 |  |
| 36 | `cs` | [[para/areas/concept/cs/data-link-layer\|data-link-layer]] | 같은 망 안에서 MAC 주소로 받을 상대를 지목해 프레임을 보내는 계층 |  |
| 37 | `cs` | [[para/areas/concept/cs/data-type\|data-type]] | 변수가 잡을 메모리의 크기와 해석 방법을 정하는 것 |  |
| 38 | `cs` | [[para/areas/concept/cs/decorator-pattern\|decorator-pattern]] | 같은 타입의 객체를 품고 앞뒤에 기능을 끼워 넣어 겹겹이 확장하는 패턴 |  |
| 39 | `cs` | [[para/areas/concept/cs/defensive-copy\|defensive-copy]] | 내부 저장소를 원본 대신 사본으로 내줘 밖에서 못 흔들게 하는 것 |  |
| 40 | `cs` | [[para/areas/concept/cs/dependency-injection\|dependency-injection]] | 필요한 객체를 스스로 만들지 않고 밖에서 만들어 넣어 주는 것 |  |
| 41 | `cs` | [[para/areas/concept/cs/dependency-inversion-principle\|dependency-inversion-principle]] | 고수준과 저수준이 서로가 아니라 같은 추상에 기대게 만드는 원칙 |  |
| 42 | `cs` | [[para/areas/concept/cs/depth-first-search\|depth-first-search]] | 갈 수 있는 데까지 들어갔다 막히면 되돌아 나오는 그래프 탐색 |  |
| 43 | `cs` | [[para/areas/concept/cs/contract-surface-enumeration\|contract-surface-enumeration]] | 계약을 바꿀 때 닿는 자리를 코드에서 전수 세고 시작하는 것. 반려 1호는 범위 누락 신호다 |  |
| 44 | `cs` | [[para/areas/concept/cs/design-pattern\|design-pattern]] | 반복되는 설계 문제와 재사용 가능한 해결 구조에 이름을 붙여 정리한 설계 지침 |  |
| 45 | `cs` | [[para/areas/concept/cs/dispatch-table\|dispatch-table]] | 값과 코드의 짝을 자료구조에 담아 분기를 조회로 바꾸는 기법 |  |
| 46 | `cs` | [[para/areas/concept/cs/divide-and-conquer\|divide-and-conquer]] | 문제를 절반씩 쪼개 각각 풀고 합쳐 로그 시간으로 줄이는 기법 |  |
| 47 | `cs` | [[para/areas/concept/cs/do-while-loop\|do-while-loop]] | 몸통을 먼저 한 번 실행한 뒤 조건을 판단하는 반복문 |  |
| 48 | `cs` | [[para/areas/concept/cs/domain-name-system\|domain-name-system]] | 이름을 IP 주소로 바꿔 주는 조회 체계 |  |
| 49 | `cs` | [[para/areas/concept/cs/dto\|dto]] | 계층 경계를 넘을 때 값을 담아 나르는 전용 객체 |  |
| 50 | `cs` | [[para/areas/concept/cs/dynamic-array\|dynamic-array]] | 고정 배열이 꽉 차면 더 큰 배열로 옮겨 담아 무한히 늘어나 보이게 한 구조 |  |
| 51 | `cs` | [[para/areas/concept/cs/encapsulation\|encapsulation]] | 필드를 닫고 메서드로만 읽고 쓰게 해 상태 변경 지점을 한곳으로 모으는 것 |  |
| 52 | `cs` | [[para/areas/concept/cs/endianness\|endianness]] | 여러 바이트 값을 어느 쪽 바이트부터 늘어놓는지의 규칙 |  |
| 53 | `cs` | [[para/areas/concept/cs/exception-handling\|exception-handling]] | 실행 중 오류로 멈추는 것을 막고 오류 흐름을 따로 적는 문법 |  |
| 54 | `cs` | [[para/areas/concept/cs/exponential-backoff\|exponential-backoff]] | 재시도 간격을 지수로 늘리고 지터를 섞어 재시도 시점이 다시 겹치는 것을 막는 전략 |  |
| 55 | `cs` | [[para/areas/concept/cs/expression-vs-statement\|expression-vs-statement]] | 값을 돌려주는 문장만 표현식이라는 포함관계. 값이 필요한 자리에 무엇이 올 수 있는지를 정한다 |  |
| 56 | `cs` | [[para/areas/concept/cs/fail-fast\|fail-fast]] | 잘못된 상태를 만나면 조용히 넘어가지 않고 그 자리에서 시끄럽게 멈추는 설계. 반대는 조용한 실패 |  |
| 57 | `cs` | [[para/areas/concept/cs/field-hiding\|field-hiding]] | 자식이 부모와 같은 이름의 필드를 선언하면 둘 다 남고 선언 타입이 어느 쪽을 볼지 정한다 |  |
| 58 | `cs` | [[para/areas/concept/cs/filesystem-path\|filesystem-path]] | 같은 파일을 가리키는 이름이 여럿인 이유와 절대·상대·정규의 차이 |  |
| 59 | `cs` | [[para/areas/concept/cs/filesystem-change-notification\|filesystem-change-notification]] | OS 가 파일 변경을 이벤트로 알려 주는 장치와 in-place 쓰기를 놓치는 사각지대 |  |
| 60 | `cs` | [[para/areas/concept/cs/floating-point\|floating-point]] | 실수를 부호·지수·가수로 쪼개 저장하는 방식과 그 오차의 근거 |  |
| 61 | `cs` | [[para/areas/concept/cs/for-loop\|for-loop]] | 초기화·조건·증감 세 조각을 한 줄에 모은 반복 구문의 실행 순서 |  |
| 62 | `cs` | [[para/areas/concept/cs/format-string\|format-string]] | 출력 틀을 문자열로 적고 값을 따로 넘겨 자리표를 채우는 방식 |  |
| 63 | `cs` | [[para/areas/concept/cs/front-controller\|front-controller]] | 모든 요청을 한 진입점이 받아 공통 처리 후 알맞은 처리기로 분배하는 배치 |  |
| 64 | `cs` | [[para/areas/concept/cs/functional-programming\|functional-programming]] | 데이터를 가진 쪽에 처리 방법을 넘겨 같은 데이터에서 다른 결과를 내는 방식 |  |
| 65 | `cs` | [[para/areas/concept/cs/generalization\|generalization]] | 여러 클래스에 중복된 코드를 공통 수퍼클래스로 끌어올리는 설계 이동 |  |
| 66 | `cs` | [[para/areas/concept/cs/generics\|generics]] | 타입을 비워 두고 쓰는 쪽이 채우게 하는 것. 매개변수화를 타입에 적용한 것 |  |
| 67 | `cs` | [[para/areas/concept/cs/grasp\|grasp]] | 「이 일을 누가 해야 하나」를 고르는 객체 책임 할당 지침 아홉 개 |  |
| 68 | `cs` | [[para/areas/concept/cs/greedy-algorithm\|greedy-algorithm]] | 지금 가장 좋아 보이는 것을 고르고 되돌아보지 않는 풀이. 정렬 기준이 전부다 |  |
| 69 | `cs` | [[para/areas/concept/cs/grid-traversal\|grid-traversal]] | 2차원 배열에서 인접 칸으로 옮겨 다니는 방향 배열과 경계 검사의 정형 |  |
| 70 | `cs` | [[para/areas/concept/cs/hash-based-collection\|hash-based-collection]] | 넣을 자리를 해시로 계산해 저장하는 컬렉션. 같음 판정을 두 단계로 묻는다 |  |
| 71 | `cs` | [[para/areas/concept/cs/hash-code\|hash-code]] | 인스턴스를 정수 하나로 요약해 같음 비교를 먼저 걸러 내고 위치 계산에 쓰는 값 |  |
| 72 | `cs` | [[para/areas/concept/cs/http-message\|http-message]] | 요청과 응답이 선 위로 오갈 때의 형식 — 시작 줄·헤더·빈 줄·본문 |  |
| 73 | `cs` | [[para/areas/concept/cs/http-method\|http-method]] | 요청이 무엇을 하려는지 밝히는 이름. 안전성과 멱등성 두 축으로 갈린다 |  |
| 74 | `cs` | [[para/areas/concept/cs/idempotency\|idempotency]] | 같은 요청이 몇 번 와도 한 번 온 것과 결과가 같게 만드는 성질. 재시도의 전제 |  |
| 75 | `cs` | [[para/areas/concept/cs/if-statement\|if-statement]] | 조건을 순서대로 따져 첫 참인 가지만 실행하는 분기 제어 |  |
| 76 | `cs` | [[para/areas/concept/cs/immutability\|immutability]] | 만든 뒤 못 바꾸는 객체 — 변경 메서드가 새 인스턴스를 돌려준다 |  |
| 77 | `cs` | [[para/areas/concept/cs/increment-operator\|increment-operator]] | 1 증감 연산에서 전위·후위에 따라 값 사용 시점이 갈리는 규칙 |  |
| 78 | `cs` | [[para/areas/concept/cs/inheritance\|inheritance]] | 부모 클래스의 멤버를 자식이 물려받는 관계와 생성자 호출 순서 |  |
| 79 | `cs` | [[para/areas/concept/cs/instance\|instance]] | new 로 확보된 메모리 덩어리와 그 시작 주소를 다루는 개념 |  |
| 80 | `cs` | [[para/areas/concept/cs/instanceof-operator\|instanceof-operator]] | 선언 타입이 아닌 실제 들어 있는 인스턴스의 타입을 묻는 검사 |  |
| 81 | `cs` | [[para/areas/concept/cs/interface-segregation-principle\|interface-segregation-principle]] | 약속을 쓰는 쪽 기준으로 잘라 안 쓰는 메서드 의존을 없애는 원칙 |  |
| 82 | `cs` | [[para/areas/concept/cs/interface\|interface]] | 무엇을 할 수 있는지만 정하고 구현은 비워 둔 타입 |  |
| 83 | `cs` | [[para/areas/concept/cs/interpreter\|interpreter]] | 소스를 한 줄씩 변환해 그때그때 실행하는 방식과 그 대가 |  |
| 84 | `cs` | [[para/areas/concept/cs/io-bound-vs-cpu-bound\|io-bound-vs-cpu-bound]] | 기다려서 느린 일과 계산해서 느린 일을 갈라 처방을 다르게 하기 |  |
| 85 | `cs` | [[para/areas/concept/cs/ip-address\|ip-address]] | 네트워크에서 기계 하나를 가리키는 번호, 포트와 짝을 이룸 |  |
| 86 | `cs` | [[para/areas/concept/cs/iterator-pattern\|iterator-pattern]] | 순회 위치를 별도 객체에 담아 컬렉션 내부 구조를 감추는 패턴 |  |
| 87 | `cs` | [[para/areas/concept/cs/javascript-type\|javascript-type]] | 변수가 아니라 값에 타입이 붙는 구조와 typeof 의 함정 |  |
| 88 | `cs` | [[para/areas/concept/cs/json\|json]] | 값마다 이름을 붙여 중첩까지 표현하는 텍스트 데이터 형식 |  |
| 89 | `cs` | [[para/areas/concept/cs/integer-precision-in-json\|integer-precision-in-json]] | 큰 정수를 JSON number 로 실으면 2^53 위 자리가 수신측 double 에서 소실되는 것 |  |
| 90 | `cs` | [[para/areas/concept/cs/lambda-expression\|lambda-expression]] | 매개변수와 처리만 남긴 식이 함수형 인터페이스 구현체로 변환됨 |  |
| 91 | `cs` | [[para/areas/concept/cs/latency-order-of-magnitude-estimation\|latency-order-of-magnitude-estimation]] | 캐시·메모리·디스크·네트워크 지연을 자릿수로 분류해 만들기 전 시스템의 병목을 근사하는 방법 |  |
| 92 | `cs` | [[para/areas/concept/cs/layered-architecture\|layered-architecture]] | 비슷한 책임을 수평 계층으로 묶고 계층 사이 호출·의존 방향을 제한하는 아키텍처 |  |
| 93 | `cs` | [[para/areas/concept/cs/length-prefix-framing\|length-prefix-framing]] | 가변 길이 데이터 앞에 길이를 적어 바이트 경계를 정하는 규칙 |  |
| 94 | `cs` | [[para/areas/concept/cs/lexical-search\|lexical-search]] | 검색어와 문서의 단어 일치를 점수화해 찾는 검색. BM25 가 대표 |  |
| 95 | `cs` | [[para/areas/concept/cs/linear-search\|linear-search]] | 앞에서부터 하나씩 비교해 찾고 만나면 멈추는 탐색 |  |
| 96 | `cs` | [[para/areas/concept/cs/linked-list\|linked-list]] | 노드가 다음 노드 주소를 들고 줄줄이 이어진 목록 |  |
| 97 | `cs` | [[para/areas/concept/cs/literal\|literal]] | 코드에 직접 적은 값, 표기 방식이 그 값의 타입을 정한다 |  |
| 98 | `cs` | [[para/areas/concept/cs/mac-address\|mac-address]] | 랜카드마다 박힌 48비트 장치 고유번호와 ARP 조회 |  |
| 99 | `cs` | [[para/areas/concept/cs/method-overriding\|method-overriding]] | 자식이 부모 메서드를 같은 선언부로 다시 정의하는 것 |  |
| 100 | `cs` | [[para/areas/concept/cs/method\|method]] | 이름 붙여 묶어 둔 기능 한 덩어리와 그 선언 네 부분 |  |
| 101 | `cs` | [[para/areas/concept/cs/multidimensional-array\|multidimensional-array]] | 원소가 다시 배열인 배열, 즉 배열의 배열 구조 |  |
| 102 | `cs` | [[para/areas/concept/cs/multiple-inheritance\|multiple-inheritance]] | 상위 타입을 둘 이상 갖는 것과 자바가 클래스에만 막은 이유 |  |
| 103 | `cs` | [[para/areas/concept/cs/mvc-pattern\|mvc-pattern]] | 화면·데이터·흐름 제어를 셋으로 갈라 두는 배치 |  |
| 104 | `cs` | [[para/areas/concept/cs/nested-class\|nested-class]] | 클래스 안의 클래스, 바깥 인스턴스 참조 유무로 넷이 갈림 |  |
| 105 | `cs` | [[para/areas/concept/cs/network-layer\|network-layer]] | 라우터가 다른 망까지 가는 경로를 정하는 계층 |  |
| 106 | `cs` | [[para/areas/concept/cs/network-protocol\|network-protocol]] | 통신하는 두 쪽이 같이 지켜야 하는 규칙과 그 층위 |  |
| 107 | `cs` | [[para/areas/concept/cs/newline-character\|newline-character]] | 줄 끝을 나타내는 제어 문자가 OS 마다 다른 것 |  |
| 108 | `cs` | [[para/areas/concept/cs/number-parsing\|number-parsing]] | 글자로 된 숫자를 해석해 수 값으로 만드는 일과 그 실패 |  |
| 109 | `cs` | [[para/areas/concept/cs/object-cloning\|object-cloning]] | 같은 내용의 새 인스턴스를 만드는 일과 얕은·깊은 복사 |  |
| 110 | `cs` | [[para/areas/concept/cs/object-equality\|object-equality]] | 같은 인스턴스인가와 내용이 같은가를 갈라 다루는 것 |  |
| 111 | `cs` | [[para/areas/concept/cs/object-graph\|object-graph]] | 객체가 객체를 참조해 만들어지는 관계의 그래프 |  |
| 112 | `cs` | [[para/areas/concept/cs/object-reference\|object-reference]] | 값 대신 인스턴스의 메모리 주소를 담는 변수 |  |
| 113 | `cs` | [[para/areas/concept/cs/observer-pattern\|observer-pattern]] | 상태가 바뀐 객체가 등록된 구독자들에게 자동으로 알리는 GoF 패턴 |  |
| 114 | `cs` | [[para/areas/concept/cs/one-based-numbering\|one-based-numbering]] | 사람이 보는 1부터의 번호와 0부터의 배열 인덱스 사이 변환과 범위 검사 |  |
| 115 | `cs` | [[para/areas/concept/cs/open-closed-principle\|open-closed-principle]] | 기능을 더할 때 기존 파일을 열지 않아도 되게 만드는 설계 원칙 |  |
| 116 | `cs` | [[para/areas/concept/cs/operator\|operator]] | 값을 계산하고 비교하는 문법 기호들과 그 계산 순서 |  |
| 117 | `cs` | [[para/areas/concept/cs/osi-model\|osi-model]] | 통신을 일곱 층으로 나누고 내려가며 헤더를 붙이는 구조 |  |
| 118 | `cs` | [[para/areas/concept/cs/overflow\|overflow]] | 연산 결과가 타입 범위를 넘어 비트가 버려지고 값이 조용히 뒤바뀌는 현상 |  |
| 119 | `cs` | [[para/areas/concept/cs/parameter-and-argument\|parameter-and-argument]] | 값을 받는 선언 쪽 자리와 실제로 넘기는 호출 쪽 값의 구분 |  |
| 120 | `cs` | [[para/areas/concept/cs/parameterization\|parameterization]] | 메서드에 박아 둔 값을 매개변수로 올려 부르는 쪽이 고르게 하는 리팩터링 |  |
| 121 | `cs` | [[para/areas/concept/cs/physical-layer\|physical-layer]] | 비트를 실제 전기 신호로 바꿔 케이블에 실어 보내는 층 |  |
| 122 | `cs` | [[para/areas/concept/cs/platform-dependency\|platform-dependency]] | 컴파일 결과물이 특정 CPU 와 OS 를 향해 만들어져 옮겨지지 않는 성질 |  |
| 123 | `cs` | [[para/areas/concept/cs/polling\|polling]] | 새 것이 있는지 클라이언트가 주기적으로 물어 실시간처럼 보이게 하는 방식 |  |
| 124 | `cs` | [[para/areas/concept/cs/polymorphism\|polymorphism]] | 같은 선언으로 실제 인스턴스 타입에 따라 다른 동작이 나오는 성질 |  |
| 125 | `cs` | [[para/areas/concept/cs/port-number\|port-number]] | 한 기계 안에서 어느 프로그램이 받을지를 가르는 번호 |  |
| 126 | `cs` | [[para/areas/concept/cs/prefix-sum\|prefix-sum]] | 구간 합을 매번 다시 더하지 않고 빠진 값만 빼고 들어온 값만 더하는 기법 |  |
| 127 | `cs` | [[para/areas/concept/cs/priority-queue\|priority-queue]] | 넣은 순서와 무관하게 가장 우선인 것이 먼저 나오는 힙 기반 자료구조 |  |
| 128 | `cs` | [[para/areas/concept/cs/process\|process]] | 실행 중인 프로그램 하나 OS 가 메모리와 자원을 묶어 주는 격리 단위 |  |
| 129 | `cs` | [[para/areas/concept/cs/process-memory-key-recovery\|process-memory-key-recovery]] | 오프라인 재현이 안 되는 키를, 그 키를 든 실행 중 프로세스의 메모리를 읽어 회수하는 것 |  |
| 130 | `cs` | [[para/areas/concept/cs/proxy-pattern\|proxy-pattern]] | 같은 타입의 대리자를 쥐게 해 실제 객체로 가는 길을 한 곳에 모으는 패턴 |  |
| 131 | `cs` | [[para/areas/concept/cs/queue\|queue]] | 한쪽으로 넣고 반대쪽으로 빼서 가장 오래된 것이 먼저 나오는 자료구조 |  |
| 132 | `cs` | [[para/areas/concept/cs/read-side-effect\|read-side-effect]] | 읽기라 이름 붙인 연산이 실제로 데이터를 고칠 때 생기는 문제 |  |
| 133 | `cs` | [[para/areas/concept/cs/recursion\|recursion]] | 메서드가 자기 자신을 다시 불러 스택에 같은 프레임이 쌓이는 방식 |  |
| 134 | `cs` | [[para/areas/concept/cs/refactoring\|refactoring]] | 동작은 그대로 두고 구조만 바꿔 다음에 고칠 비용을 줄이는 작업 |  |
| 135 | `cs` | [[para/areas/concept/cs/remote-procedure-call\|remote-procedure-call]] | 다른 컴퓨터의 객체 호출을 지역 호출처럼 보이게 하는 통신 구조 |  |
| 136 | `cs` | [[para/areas/concept/cs/repository-pattern\|repository-pattern]] | 도메인 객체의 저장·조회를 컬렉션 같은 계약으로 추상화해 저장 방식을 숨기는 패턴 |  |
| 137 | `cs` | [[para/areas/concept/cs/rest-api\|rest-api]] | URL 은 자원을 가리키고 행위는 HTTP 메서드가 맡는 API 설계 방식 |  |
| 138 | `cs` | [[para/areas/concept/cs/role-based-entity\|role-based-entity]] | 같은 테이블을 도메인마다 필요한 만큼만 보는 엔티티로 쪼개기 |  |
| 139 | `cs` | [[para/areas/concept/cs/rust-ownership-and-borrowing\|rust-ownership-and-borrowing]] | 값의 책임자를 소유자 하나로 정하고 나머지 접근은 빌림으로 표현하는 컴파일 시점 자원 관리 규칙 |  |
| 140 | `cs` | [[para/areas/concept/cs/semaphore\|semaphore]] | 허가증 N 장으로 동시에 도는 작업 수에 상한을 두는 장치 |  |
| 141 | `cs` | [[para/areas/concept/cs/separation-of-concerns\|separation-of-concerns]] | 다른 이유로 변하는 코드를 별도 영역에 배치해 변경의 파급 범위를 줄이는 설계 원칙 |  |
| 142 | `cs` | [[para/areas/concept/cs/serialization\|serialization]] | 참조로 얽힌 객체를 파일·네트워크가 받는 바이트 한 줄로 펴는 것 |  |
| 143 | `cs` | [[para/areas/concept/cs/server-sent-events\|server-sent-events]] | 연결을 열어 둔 채 서버가 클라이언트로만 계속 밀어 보내는 통신 |  |
| 144 | `cs` | [[para/areas/concept/cs/service-layer\|service-layer]] | 업무 로직과 트랜잭션 제어를 컨트롤러에서 떼어 낸 계층 |  |
| 145 | `cs` | [[para/areas/concept/cs/short-circuit-evaluation\|short-circuit-evaluation]] | 앞의 값으로 결과가 정해지면 뒤를 계산하지 않는 논리 연산 규칙 |  |
| 146 | `cs` | [[para/areas/concept/cs/simulation\|simulation]] | 특별한 알고리즘 없이 문제가 시키는 절차를 그대로 옮기는 풀이 유형 |  |
| 147 | `cs` | [[para/areas/concept/cs/singleton-pattern\|singleton-pattern]] | 생성자를 닫고 입구를 하나만 두어 인스턴스를 하나로 묶는 설계 |  |
| 148 | `cs` | [[para/areas/concept/cs/socket-binding\|socket-binding]] | 소켓에 내 쪽 IP·포트를 붙여 어디로 온 접속을 받을지 정하는 일 |  |
| 149 | `cs` | [[para/areas/concept/cs/socket\|socket]] | 두 프로그램 사이에 뚫린 통로의 끝, 스트림으로 데이터가 오간다 |  |
| 150 | `cs` | [[para/areas/concept/cs/solid-principles\|solid-principles]] | 나중에 고치기 쉬운 구조인지를 재는 객체지향 설계 기준 다섯 |  |
| 151 | `cs` | [[para/areas/concept/cs/sorting\|sorting]] | 순서를 만드는 것, 실제로 정할 것은 비교 함수의 기준뿐 |  |
| 152 | `cs` | [[para/areas/concept/cs/stack\|stack]] | 한쪽 끝에서만 넣고 빼는 목록. 가장 최근 것을 공짜로 알려 준다 |  |
| 153 | `cs` | [[para/areas/concept/cs/standard-input\|standard-input]] | 프로그램이 사용자에게서 값을 받는 기본 통로. 바이트라 감싸야 타입이 읽힌다 |  |
| 154 | `cs` | [[para/areas/concept/cs/stateless-protocol\|stateless-protocol]] | 세션을 두지 않고 요청마다 필요한 정보를 스스로 담아 독립 처리하는 통신 규약 |  |
| 155 | `cs` | [[para/areas/concept/cs/static-and-dynamic-content\|static-and-dynamic-content]] | 응답이 파일로 이미 있는가 요청받고 나서 만들어지는가. 웹서버와 WAS를 가른다 |  |
| 156 | `cs` | [[para/areas/concept/cs/static-member\|static-member]] | 멤버가 클래스에 붙느냐 인스턴스에 붙느냐. 부르는 법과 닿는 상태가 갈린다 |  |
| 157 | `cs` | [[para/areas/concept/cs/strategy-pattern\|strategy-pattern]] | 교체 가능한 알고리즘들을 공통 인터페이스 뒤의 객체로 분리해 호출부 조건문 수정 없이 추가하게 하는 패턴 |  |
| 158 | `cs` | [[para/areas/concept/cs/string-manipulation\|string-manipulation]] | 자르고 찾고 뒤집는 몇 개의 연산으로 대부분의 문자열 문제를 끝내는 법 |  |
| 159 | `cs` | [[para/areas/concept/cs/subnet\|subnet]] | IP 주소를 어느 망인가와 그 안의 몇 번인가로 가르는 선을 긋는 문제 |  |
| 160 | `cs` | [[para/areas/concept/cs/switch-statement\|switch-statement]] | 값 하나를 여러 후보와 견주어 맞는 곳부터 실행하는 조건문 |  |
| 161 | `cs` | [[para/areas/concept/cs/tcp\|tcp]] | 바이트를 보낸 순서대로 빠짐없이 상대에게 넘겨 주는 연결형 전송 프로토콜 |  |
| 162 | `cs` | [[para/areas/concept/cs/template-method-pattern\|template-method-pattern]] | 일의 순서는 부모가 갖고 달라지는 단계만 자식이 채우게 하는 구조 |  |
| 163 | `cs` | [[para/areas/concept/cs/ternary-operator\|ternary-operator]] | 조건에 따라 두 값 중 하나를 골라 돌려주는 표현식 |  |
| 164 | `cs` | [[para/areas/concept/cs/this-reference\|this-reference]] | 인스턴스 메서드에 컴파일러가 숨겨 넘기는 대상 인스턴스의 주소 |  |
| 165 | `cs` | [[para/areas/concept/cs/thread-join\|thread-join]] | 다른 흐름이 끝날 때까지 지금 흐름을 세워 그 결과를 안전하게 읽는 것 |  |
| 166 | `cs` | [[para/areas/concept/cs/three-way-merge\|three-way-merge]] | 공통 기준판까지 세 판을 비교해 한쪽만 바꾼 칸은 자동으로 합치고 둘 다 다르게 바꾼 칸만 충돌로 남기는 병합 |  |
| 167 | `cs` | [[para/areas/concept/cs/thread-local\|thread-local]] | 필드 하나가 흐름마다 다른 값을 갖게 해 잠그는 대신 공유를 없애는 것 |  |
| 168 | `cs` | [[para/areas/concept/cs/thread-state\|thread-state]] | 만들어진 실행 흐름이 끝날 때까지 지나가는 단계. start는 실행이 아니라 대기줄 |  |
| 169 | `cs` | [[para/areas/concept/cs/thread\|thread]] | 한 프로그램 안에서 따로 흐르는 실행 흐름 하나. 흐름을 여럿으로 늘린다 |  |
| 170 | `cs` | [[para/areas/concept/cs/time-complexity\|time-complexity]] | 입력 크기 대비 연산 증가율. 제약을 보고 쓸 알고리즘을 고르는 기준 |  |
| 171 | `cs` | [[para/areas/concept/cs/transport-layer\|transport-layer]] | 끝에서 끝까지 온전한 도착을 책임지고 포트로 프로그램을 식별하는 층 |  |
| 172 | `cs` | [[para/areas/concept/cs/twos-complement\|twos-complement]] | 음수를 비트로 저장하는 방식. 1의 보수에 1을 더해 0 중복과 덧셈 문제를 해결 |  |
| 173 | `cs` | [[para/areas/concept/cs/type-casting\|type-casting]] | 상속 관계에서 참조 변수 타입을 부모·자식 쪽으로 바꾸는 업다운 캐스팅 |  |
| 174 | `cs` | [[para/areas/concept/cs/unicode\|unicode]] | 전세계 문자에 번호를 매긴 표준과 그 번호를 바이트로 담는 UTF 인코딩 |  |
| 175 | `cs` | [[para/areas/concept/cs/universal-scalability-law\|universal-scalability-law]] | 동시 처리 단위를 늘릴수록 경쟁·일관성 비용으로 처리량이 꺾이는 모델 |  |
| 176 | `cs` | [[para/areas/concept/cs/url\|url]] | 자원을 위치로 가리키는 URL 과 이름으로 가리키는 URN 을 묶는 상위 식별자 |  |
| 177 | `cs` | [[para/areas/concept/cs/variable-scope\|variable-scope]] | 같은 이름이 여러 층에 있을 때 가장 가까운 층을 고르는 이름 해석 순서 |  |
| 178 | `cs` | [[para/areas/concept/cs/variable\|variable]] | 값을 담을 메모리를 타입과 이름으로 확보하는 선언, 그리고 값을 넣는 할당 |  |
| 179 | `cs` | [[para/areas/concept/cs/web-application\|web-application]] | 설치 없이 브라우저 위에서 통신으로 쓰는 비설치형 클라이언트 서버 소프트웨어 |  |
| 180 | `cs` | [[para/areas/concept/cs/web-server\|web-server]] | 요청을 받아 이미 파일로 있는 정적 자원을 그대로 내보내는 프로그램 |  |
| 181 | `cs` | [[para/areas/concept/cs/websocket\|websocket]] | 연결을 열어 두고 양쪽이 아무 때나 보내는 양방향 통신과 그 위의 메시징 규약 |  |
| 182 | `cs` | [[para/areas/concept/cs/while-loop\|while-loop]] | 조건을 먼저 검사하고 참인 동안 반복하는 제어문. 거짓이면 한 번도 안 돈다 |  |
| 183 | `cs` | [[para/areas/concept/cs/wireless-lan\|wireless-lan]] | 전파로 통신하는 LAN 과 유선 구간을 이어 주는 액세스 포인트 |  |
| 184 | `cs` | [[para/areas/concept/cs/xml\|xml]] | 태그로 값을 감싸 데이터를 나무 구조로 적고 태그를 직접 정의하는 텍스트 형식 |  |
| 185 | `back` | [[para/areas/concept/back/annotation-retention\|annotation-retention]] | 직접 만든 애노테이션이 소스·클래스파일·실행중 메모리 중 어디까지 살아남을지 정하는 선언 |  |
| 186 | `back` | [[para/areas/concept/back/annotation-target\|annotation-target]] | 직접 만든 애노테이션을 붙일 수 있는 선언 종류를 제한해 컴파일 단계에서 걸러내는 장치 |  |
| 187 | `back` | [[para/areas/concept/back/annotation\|annotation]] | 선언에 붙이는 표시인데 주석과 달리 컴파일러와 JVM 이 읽어 동작에 반영한다 |  |
| 188 | `back` | [[para/areas/concept/back/aop\|aop]] | 여기저기 흩어진 공통 처리를 한 곳에 모으고 적용 지점을 조건으로 적어 호출부 앞뒤에 끼워 넣는 것 |  |
| 189 | `back` | [[para/areas/concept/back/apache-poi\|apache-poi]] | 엑셀 파일을 바이트가 아니라 워크북·시트·행·셀 객체로 다루게 해 주는 자바 라이브러리 |  |
| 190 | `back` | [[para/areas/concept/back/api-documentation\|api-documentation]] | 코드에 붙인 애노테이션에서 API 명세와 시험 화면을 자동으로 뽑아내는 방식 |  |
| 191 | `back` | [[para/areas/concept/back/api-response-envelope\|api-response-envelope]] | 모든 API 응답을 결과코드·메시지·데이터라는 같은 껍데기로 감싸 모양을 고정하는 설계 |  |
| 192 | `back` | [[para/areas/concept/back/application-event\|application-event]] | 무슨 일이 일어났다만 알리고 처리는 듣는 쪽이 정하게 해 호출부가 상대를 모르게 만드는 장치 |  |
| 193 | `back` | [[para/areas/concept/back/attribute-scope\|attribute-scope]] | 웹에서 값을 담는 네 보관소. 어디에 담느냐가 그 값의 수명과 공유 범위를 정한다 |  |
| 194 | `back` | [[para/areas/concept/back/autoboxing\|autoboxing]] | 기본 타입과 래퍼 타입 사이 변환 호출을 컴파일러가 코드에 몰래 끼워 넣어 주는 것 |  |
| 195 | `back` | [[para/areas/concept/back/autowired\|autowired]] | 넣을 빈을 설정에 적지 않고 표시만 하면 컨테이너가 타입을 보고 찾아 넣는 주입 방식 |  |
| 196 | `back` | [[para/areas/concept/back/bean-definition\|bean-definition]] | 컨테이너에 어떤 클래스로 무슨 이름의 객체를 만들고 무엇을 넣을지 적는 선언 |  |
| 197 | `back` | [[para/areas/concept/back/bean-post-processor\|bean-post-processor]] | 컨테이너가 빈을 만든 직후 끼어들어 손대는 확장점. 스프링 애노테이션이 도는 실제 이유 |  |
| 198 | `back` | [[para/areas/concept/back/bean-scope\|bean-scope]] | 컨테이너가 빈을 몇 개 만들고 언제까지 살릴지 정하는 설정. 기본은 공유되는 하나 |  |
| 199 | `back` | [[para/areas/concept/back/binary-io\|binary-io]] | 값을 사람이 읽는 문자로 바꾸지 않고 타입별 비트 표현 그대로 주고받는 입출력 |  |
| 200 | `back` | [[para/areas/concept/back/buffered-stream\|buffered-stream]] | 1바이트씩 부르는 코드는 그대로 두고 실제 통로에는 덩어리로 내보내 시스템콜 횟수를 줄이는 껍데기 |  |
| 201 | `back` | [[para/areas/concept/back/byte-array-stream\|byte-array-stream]] | 통로의 끝이 파일이나 네트워크가 아니라 메모리 바이트 배열인 스트림 |  |
| 202 | `back` | [[para/areas/concept/back/bytecode\|bytecode]] | 기계어까지 내리지 않고 중간 형태로만 컴파일해 실행은 환경별 가상머신에 맡기는 하이브리드 실행 모델 |  |
| 203 | `back` | [[para/areas/concept/back/cgi\|cgi]] | 웹 서버가 외부 프로그램을 실행해 그 출력을 응답으로 돌려주는 규약 |  |
| 204 | `back` | [[para/areas/concept/back/character-stream\|character-stream]] | 바이트 대신 char가 흐르는 Java Reader/Writer 계열과 인코딩 변환층 |  |
| 205 | `back` | [[para/areas/concept/back/class-file-format\|class-file-format]] | JVM이 읽는 .class 파일의 바이트 배치 규격과 매직넘버 순서 |  |
| 206 | `back` | [[para/areas/concept/back/class-loading\|class-loading]] | .class를 읽어 JVM 안에 클래스를 세우고 static을 초기화하는 시점 |  |
| 207 | `back` | [[para/areas/concept/back/class-metadata\|class-metadata]] | 실행 중에 인스턴스의 타입 정보를 객체로 받아 다루는 리플렉션 진입점 |  |
| 208 | `back` | [[para/areas/concept/back/classpath\|classpath]] | JVM에 .class 파일이 어디 있는지 알려주는 탐색 경로 옵션 |  |
| 209 | `back` | [[para/areas/concept/back/compensating-transaction\|compensating-transaction]] | 트랜잭션에 못 들어오는 외부 쓰기를 실패 시 «되돌리는 쓰기» 로 짝지어 all-or-nothing 처럼 만드는 것 |  |
| 210 | `back` | [[para/areas/concept/back/connection-lifetime-mismatch\|connection-lifetime-mismatch]] | 풀의 커넥션 수명이 중간 계층 유휴 타임아웃보다 길어 죽은 연결을 재사용하는 장애 |  |
| 211 | `back` | [[para/areas/concept/back/connection-pool-sizing-formula\|connection-pool-sizing-formula]] | 커넥션 풀 최대 크기 시작점을 코어 수로 계산하는 경험칙 |  |
| 212 | `back` | [[para/areas/concept/back/constant-pool\|constant-pool]] | .class 안에서 이름·문자열·참조를 한 번만 두고 인덱스로 가리키는 표 |  |
| 213 | `back` | [[para/areas/concept/back/context-hierarchy\|context-hierarchy]] | 스프링 IoC 컨테이너를 루트와 서블릿별 자식으로 나눠 빈을 공유하는 구조 |  |
| 214 | `back` | [[para/areas/concept/back/data-io-stream\|data-io-stream]] | 바이트 스트림을 감싸 int·문자열 같은 타입 단위로 읽고 쓰게 하는 층 |  |
| 215 | `back` | [[para/areas/concept/back/data-source\|data-source]] | 커넥션 획득 방법을 감싼 인터페이스 — 직접 생성인지 풀인지 숨긴다 |  |
| 216 | `back` | [[para/areas/concept/back/date-time\|date-time]] | 시각을 문자열이 아니라 전용 타입으로 담고 표시할 때 형식을 입히는 것 |  |
| 217 | `back` | [[para/areas/concept/back/declarative-transaction\|declarative-transaction]] | 트랜잭션 경계를 코드 대신 애너테이션 표식으로 적고 프록시가 처리하는 것 |  |
| 218 | `back` | [[para/areas/concept/back/default-initialization\|default-initialization]] | new로 확보한 메모리는 타입별 기본값으로 자동 채워지고 지역변수는 아니다 |  |
| 219 | `back` | [[para/areas/concept/back/default-method\|default-method]] | 인터페이스가 몸통을 미리 구현해 두어 구현체가 안 채워도 되게 하는 문법 |  |
| 220 | `back` | [[para/areas/concept/back/dispatcher-servlet\|dispatcher-servlet]] | 모든 요청을 받아 처리할 컨트롤러·메서드를 고르는 프론트 컨트롤러 |  |
| 221 | `back` | [[para/areas/concept/back/distributed-session\|distributed-session]] | 서버가 여러 대가 되면 깨지는 메모리 세션을 외부 저장소로 빼는 것 |  |
| 222 | `back` | [[para/areas/concept/back/dynamic-proxy\|dynamic-proxy]] | 인터페이스만으로 실행 중에 구현체를 만들고 호출을 한 곳으로 모으는 것 |  |
| 223 | `back` | [[para/areas/concept/back/dynamic-sql\|dynamic-sql]] | 넘어온 값에 따라 SQL 문장 조각을 XML 태그로 만들어 내는 것 |  |
| 224 | `back` | [[para/areas/concept/back/exception-handler\|exception-handler]] | 요청 처리 중 난 예외를 어디서 잡아 무엇을 보여 줄지 정하는 장치 |  |
| 225 | `back` | [[para/areas/concept/back/expression-language\|expression-language]] | JSP에서 보관소의 값을 자바 코드 없이 꺼내는 표기법 |  |
| 226 | `back` | [[para/areas/concept/back/externalized-configuration\|externalized-configuration]] | 환경마다 다르거나 비밀인 값을 코드 밖 파일에 두고 실행 시 주입하는 것 |  |
| 227 | `back` | [[para/areas/concept/back/factory-bean\|factory-bean]] | 생성자로 못 만드는 객체를 메서드 호출 결과로 스프링 컨테이너에 담는 법 |  |
| 228 | `back` | [[para/areas/concept/back/file-class\|file-class]] | 파일 내용이 아니라 존재·속성·목록을 다루는 자바 표준 객체 |  |
| 229 | `back` | [[para/areas/concept/back/functional-interface\|functional-interface]] | 추상메서드가 하나뿐인 인터페이스. 람다가 채울 자리를 컴파일러가 특정하는 근거 |  |
| 230 | `back` | [[para/areas/concept/back/garbage-collection\|garbage-collection]] | 아무도 가리키지 않게 된 인스턴스의 메모리를 런타임이 알아서 회수하는 것 |  |
| 231 | `back` | [[para/areas/concept/back/generated-keys\|generated-keys]] | insert 뒤 서버가 발급한 auto_increment 값을 그 문장으로부터 되받는 법 |  |
| 232 | `back` | [[para/areas/concept/back/generic-servlet\|generic-servlet]] | Servlet 인터페이스의 다섯 중 넷을 미리 구현하고 service만 남긴 추상 클래스 |  |
| 233 | `back` | [[para/areas/concept/back/handler-interceptor\|handler-interceptor]] | 요청 처리의 앞·뒤·끝 세 지점에 공통 코드를 끼워 넣는 스프링 장치 |  |
| 234 | `back` | [[para/areas/concept/back/handler-method-argument\|handler-method-argument]] | 컨트롤러 메서드의 매개변수를 프레임워크가 타입과 표식을 보고 채워 주는 규칙 |  |
| 235 | `back` | [[para/areas/concept/back/http-servlet\|http-servlet]] | GenericServlet을 상속해 HTTP 캐스팅까지 채워 doGet·doPost만 재정의하게 한 클래스 |  |
| 236 | `back` | [[para/areas/concept/back/http-session\|http-session]] | 서버가 클라이언트 한 명당 하나씩 들고 요청보다 오래 살아야 할 값을 담는 보관소 |  |
| 237 | `back` | [[para/areas/concept/back/io-stream\|io-stream]] | 통로 끝이 무엇이든 같은 메서드로 읽고 쓰는 단방향 데이터 통로 |  |
| 238 | `back` | [[para/areas/concept/back/ioc-container\|ioc-container]] | 객체를 대신 만들어 두고 필요한 곳에 넣어 주는 스프링 저장소 |  |
| 239 | `back` | [[para/areas/concept/back/java-compilation-unit\|java-compilation-unit]] | 소스 하나가 들어가고 클래스마다 class 파일 하나가 나오는 단위 |  |
| 240 | `back` | [[para/areas/concept/back/java-config\|java-config]] | 스프링 설정을 XML 대신 자바 클래스에 애노테이션으로 적는 방식 |  |
| 241 | `back` | [[para/areas/concept/back/java-ee\|java-ee]] | 기업용 기술을 인터페이스 규격으로 적어 둔 명세 문서 묶음 |  |
| 242 | `back` | [[para/areas/concept/back/javadoc\|javadoc]] | 선언 앞 주석에서 HTML API 문서를 뽑아내는 도구와 태그 문법 |  |
| 243 | `back` | [[para/areas/concept/back/jdbc\|jdbc]] | 자바가 DB 에 접속·질의할 때 부르는 표준 인터페이스와 드라이버 |  |
| 244 | `back` | [[para/areas/concept/back/jdk\|jdk]] | 실행에 필요한 꾸러미와 개발까지 되는 꾸러미의 포함 관계 |  |
| 245 | `back` | [[para/areas/concept/back/jsp-action-tag\|jsp-action-tag]] | 실행 시점에 보관소 객체를 꺼내거나 실행을 넘기는 jsp 전용 태그 |  |
| 246 | `back` | [[para/areas/concept/back/jsp-directive\|jsp-directive]] | 번역 시점에 이 파일을 어떻게 서블릿으로 만들지 지시하는 문법 |  |
| 247 | `back` | [[para/areas/concept/back/jsp-scripting-element\|jsp-scripting-element]] | JSP 각 조각이 번역된 서블릿의 어느 자리에 놓이는지 정하는 문법 |  |
| 248 | `back` | [[para/areas/concept/back/jsp\|jsp]] | HTML 에 자바를 섞어 쓰고 컨테이너가 서블릿으로 번역해 실행 |  |
| 249 | `back` | [[para/areas/concept/back/jstl-core-tag\|jstl-core-tag]] | 출력·변수·흐름 제어·URL 을 태그로 처리하는 JSTL 기본 모듈 |  |
| 250 | `back` | [[para/areas/concept/back/jstl-format-tag\|jstl-format-tag]] | 날짜·숫자를 문자열과 오가게 바꾸는 JSTL 형식 지정 모듈 |  |
| 251 | `back` | [[para/areas/concept/back/jstl\|jstl]] | JSP 의 자바 코드를 태그로 대체하는 표준 태그 라이브러리 |  |
| 252 | `back` | [[para/areas/concept/back/jvm-stack\|jvm-stack]] | 메서드 호출마다 프레임을 쌓고 끝나면 버리는 스택 메모리 영역 |  |
| 253 | `back` | [[para/areas/concept/back/jvm\|jvm]] | 바이트코드를 OS 위에서 실행해 한 번 짜서 어디서나 돌게 하는 층 |  |
| 254 | `back` | [[para/areas/concept/back/jwt\|jwt]] | 정보를 담고 서명해 서버 저장 없이 위조 여부를 확인하는 토큰 |  |
| 255 | `back` | [[para/areas/concept/back/load-on-startup\|load-on-startup]] | 서블릿을 첫 요청이 아닌 앱 기동 때 미리 초기화하는 설정 |  |
| 256 | `back` | [[para/areas/concept/back/lombok\|lombok]] | 애노테이션 프로세서로 getter·setter 를 컴파일 때 생성 |  |
| 257 | `back` | [[para/areas/concept/back/main-method\|main-method]] | JVM 이 실행 시 찾아 부르는 고정 형식의 프로그램 진입점 |  |
| 258 | `back` | [[para/areas/concept/back/method-reference\|method-reference]] | 기존 메서드 하나를 함수형 인터페이스 구현으로 쓰는 :: 표기 |  |
| 259 | `back` | [[para/areas/concept/back/modifier-flags\|modifier-flags]] | public·static 지정자가 정수 비트로 저장되고 리플렉션이 읽음 |  |
| 260 | `back` | [[para/areas/concept/back/multipart-form-data\|multipart-form-data]] | 파일 바이트와 문자열을 경계로 나눠 한 요청에 싣는 본문 형식 |  |
| 261 | `back` | [[para/areas/concept/back/mybatis-spring\|mybatis-spring]] | MyBatis 설정과 객체 생성을 스프링 컨테이너에 넘기는 연동 |  |
| 262 | `back` | [[para/areas/concept/back/mybatis\|mybatis]] | SQL 을 XML 로 빼고 id 로 불러 실행하는 SQL 매퍼 |  |
| 263 | `back` | [[para/areas/concept/back/n-plus-one\|n-plus-one]] | 목록 조회 뒤 연관 데이터를 항목마다 다시 질의하는 문제 |  |
| 264 | `back` | [[para/areas/concept/back/object-class\|object-class]] | 모든 클래스가 물려받는 상속 계층의 뿌리와 기본 메서드 여섯 |  |
| 265 | `back` | [[para/areas/concept/back/odbc\|odbc]] | DB 종류가 달라도 같은 함수로 접속하게 만든 드라이버 표준 API |  |
| 266 | `back` | [[para/areas/concept/back/ognl\|ognl]] | 점으로 이은 문자열 경로로 객체 안의 값을 읽고 쓰는 표현 언어 |  |
| 267 | `back` | [[para/areas/concept/back/optimistic-lock\|optimistic-lock]] | 잠그지 않고 읽되 저장 시점에 버전 컬럼으로 충돌을 확인하는 방식 |  |
| 268 | `back` | [[para/areas/concept/back/osiv\|osiv]] | 영속성 컨텍스트를 요청이 끝날 때까지 열어 두고 커넥션을 붙드는 패턴 |  |
| 269 | `back` | [[para/areas/concept/back/output-escaping\|output-escaping]] | 값을 문서에 꽂을 때 문법 문자로 읽히지 않게 치환해 XSS 를 막는 것 |  |
| 270 | `back` | [[para/areas/concept/back/package\|package]] | 클래스를 폴더 구조와 대응시켜 묶고 이름을 구분하는 문법 |  |
| 271 | `back` | [[para/areas/concept/back/page-context\|page-context]] | JSP 페이지 하나의 실행 상태와 다른 보관소들로 가는 입구를 겸하는 객체 |  |
| 272 | `back` | [[para/areas/concept/back/pagination\|pagination]] | 전체를 한 번에 안 보내고 시작 행과 개수로 끊어 가져오는 것 |  |
| 273 | `back` | [[para/areas/concept/back/persistence-context\|persistence-context]] | 엔티티를 DB 에 보내기 전까지 들고 캐시와 변경 감지를 하는 메모리 공간 |  |
| 274 | `back` | [[para/areas/concept/back/persistence-framework\|persistence-framework]] | 객체와 테이블 사이 반복을 대신하는 층 SQL 을 사람이 쓰나 기계가 쓰나로 갈림 |  |
| 275 | `back` | [[para/areas/concept/back/prepared-statement\|prepared-statement]] | SQL 뼈대와 값을 따로 보내 인젝션을 막는 JDBC 문장 객체 |  |
| 276 | `back` | [[para/areas/concept/back/property-editor\|property-editor]] | 설정 파일의 문자열을 자바 타입으로 바꿔 주는 스프링 변환기 |  |
| 277 | `back` | [[para/areas/concept/back/raw-type\|raw-type]] | 제네릭 클래스를 타입 인자 없이 써서 검사가 사라진 하위 호환용 상태 |  |
| 278 | `back` | [[para/areas/concept/back/redirect\|redirect]] | 응답 대신 다른 주소로 다시 요청하라고 답해 요청이 두 번 일어나게 하는 것 |  |
| 279 | `back` | [[para/areas/concept/back/reflective-annotation-access\|reflective-annotation-access]] | 선언에 붙은 애노테이션을 실행 중에 꺼내 값을 읽는 자바 API |  |
| 280 | `back` | [[para/areas/concept/back/reflective-field-access\|reflective-field-access]] | 필드를 이름으로 찾아 private 이어도 값을 읽고 쓰는 자바 API |  |
| 281 | `back` | [[para/areas/concept/back/reflective-instantiation\|reflective-instantiation]] | new 없이 실행 중에 고른 생성자로 인스턴스를 만드는 자바 API |  |
| 282 | `back` | [[para/areas/concept/back/reflective-invocation\|reflective-invocation]] | 메서드를 이름으로 찾아 Method 객체로 호출하는 자바 API |  |
| 283 | `back` | [[para/areas/concept/back/request-dispatcher\|request-dispatcher]] | 한 서블릿이 다른 서블릿을 불러 같은 응답에 끼워 넣는 장치 |  |
| 284 | `back` | [[para/areas/concept/back/request-mapping\|request-mapping]] | URL·HTTP 메서드와 컨트롤러 메서드를 잇는 스프링 표식 |  |
| 285 | `back` | [[para/areas/concept/back/request-parameter\|request-parameter]] | 클라이언트가 실어 보낸 이름=값 쌍을 서블릿이 꺼내는 통로 |  |
| 286 | `back` | [[para/areas/concept/back/request-response\|request-response]] | 컨테이너가 요청마다 만들어 넘기는 입력·출력 두 객체 |  |
| 287 | `back` | [[para/areas/concept/back/response-body\|response-body]] | 컨트롤러 리턴값을 뷰 이름이 아닌 응답 본문으로 해석시키는 규칙 |  |
| 288 | `back` | [[para/areas/concept/back/result-map\|result-map]] | 컬럼과 자바 프로퍼티 대응을 따로 선언해 조인 결과를 객체로 조립 |  |
| 289 | `back` | [[para/areas/concept/back/result-set\|result-set]] | 조회 결과 위에 놓인 커서로 한 행씩 옮겨 가며 값을 꺼내는 것 |  |
| 290 | `back` | [[para/areas/concept/back/servlet-container-initializer\|servlet-container-initializer]] | 컨테이너 시작 때 jar 안의 클래스를 찾아 불러 주는 등록 규약 |  |
| 291 | `back` | [[para/areas/concept/back/servlet-container\|servlet-container]] | 서블릿을 만들고 부르고 정리하며 흐름을 대신 갖는 실행 환경 |  |
| 292 | `back` | [[para/areas/concept/back/servlet-context\|servlet-context]] | 앱마다 하나씩 있는 공용 저장소 겸 컨테이너와의 창구 객체 |  |
| 293 | `back` | [[para/areas/concept/back/servlet-filter\|servlet-filter]] | 요청이 서블릿에 닿기 전과 응답이 나가기 전에 끼어드는 부품 |  |
| 294 | `back` | [[para/areas/concept/back/servlet-lifecycle\|servlet-lifecycle]] | 컨테이너가 서블릿을 만들고 준비시키고 부르고 버리는 정해진 순서 |  |
| 295 | `back` | [[para/areas/concept/back/servlet-listener\|servlet-listener]] | 컨테이너 안에서 생기고 없어지는 이벤트를 통보받는 객체 |  |
| 296 | `back` | [[para/areas/concept/back/servlet\|servlet]] | HTTP 요청 하나를 받아 응답 하나를 만드는 서버 측 자바 컴포넌트 |  |
| 297 | `back` | [[para/areas/concept/back/slack-bot\|slack-bot]] | 반복 작업 프로그램의 명령과 결과를 Slack 에서 주고받게 만든 업무 인터페이스 |  |
| 298 | `back` | [[para/areas/concept/back/spring-boot\|spring-boot]] | 스프링 설정을 기본값으로 밀어 넣고 서버까지 품은 위층 |  |
| 299 | `back` | [[para/areas/concept/back/spring-framework\|spring-framework]] | 애플리케이션 뼈대를 미리 만들어 두고 그 안에 내 클래스를 끼우게 하는 자바 프레임워크 |  |
| 300 | `back` | [[para/areas/concept/back/spring-model\|spring-model]] | 컨트롤러가 뷰에게 값을 넘기는 통로. request.setAttribute 자리를 대신한다 |  |
| 301 | `back` | [[para/areas/concept/back/spring-security\|spring-security]] | 모든 요청 앞에 필터를 세워 누구인가(인증)와 해도 되는가(인가)를 검사 |  |
| 302 | `back` | [[para/areas/concept/back/sql-injection\|sql-injection]] | 입력 문자열이 SQL 문장의 일부로 파싱되어 의도 밖 문장이 실행되는 것 |  |
| 303 | `back` | [[para/areas/concept/back/sql-session\|sql-session]] | 연결 하나를 품고 SQL 문자열과 값을 받아 실행해 주는 객체. JDBC 반복을 감춘다 |  |
| 304 | `back` | [[para/areas/concept/back/stereotype-annotation\|stereotype-annotation]] | 이 클래스를 컨테이너에 담으라는 표식. 스캔이 훑어 빈으로 만든다 |  |
| 305 | `back` | [[para/areas/concept/back/string-builder\|string-builder]] | 문자열을 새로 만들지 않고 그 자리에서 고쳐 쓰는 가변 버퍼 |  |
| 306 | `back` | [[para/areas/concept/back/string-comparison\|string-comparison]] | ==는 주소를 equals는 내용을 비교한다. 문자열 풀이 그 차이를 흐린다 |  |
| 307 | `back` | [[para/areas/concept/back/template-engine\|template-engine]] | 틀과 데이터를 합쳐 문서를 만들어 주는 도구. 코드와 화면을 가른다 |  |
| 308 | `back` | [[para/areas/concept/back/template-fragment\|template-fragment]] | 여러 화면이 함께 쓰는 부분을 한 파일에 두고 이름으로 끼워 넣는 것 |  |
| 309 | `back` | [[para/areas/concept/back/terminal-state-ttl\|terminal-state-ttl]] | 진행 중인 큐 키에는 만료를 안 걸고 작업이 끝난 시점에만 TTL을 주는 방식 |  |
| 310 | `back` | [[para/areas/concept/back/thymeleaf\|thymeleaf]] | HTML 파일 그대로가 템플릿인 엔진. 브라우저로 열어도 화면이 보인다 |  |
| 311 | `back` | [[para/areas/concept/back/tomcat\|tomcat]] | 서블릿 규격 구현체. 웹서버와 웹컨테이너를 한 프로세스에 가진 WAS |  |
| 312 | `back` | [[para/areas/concept/back/transaction-propagation\|transaction-propagation]] | 트랜잭션 메서드가 다른 트랜잭션 안에서 불릴 때의 합류·분리 규칙 |  |
| 313 | `back` | [[para/areas/concept/back/try-with-resources\|try-with-resources]] | 블록을 어떤 경로로 나가든 선언한 자원의 close 를 자동 호출하는 문법 |  |
| 314 | `back` | [[para/areas/concept/back/type-alias\|type-alias]] | 패키지 포함 정규 클래스명에 짧은 별칭을 등록해 XML 에서 그 이름으로 가리킴 |  |
| 315 | `back` | [[para/areas/concept/back/type-erasure\|type-erasure]] | 제네릭 타입 인자가 컴파일 후 지워져 런타임에는 구분이 사라지는 것 |  |
| 316 | `back` | [[para/areas/concept/back/type-promotion\|type-promotion]] | 산술 연산 시 피연산자 타입을 자동으로 맞추는 규칙. 정수 최소 단위는 int |  |
| 317 | `back` | [[para/areas/concept/back/varargs\|varargs]] | 점 셋으로 인수 개수를 호출 쪽이 정하게 하고 받는 쪽은 배열로 받는 문법 |  |
| 318 | `back` | [[para/areas/concept/back/view-resolver\|view-resolver]] | 컨트롤러가 돌려준 뷰 이름에 접두·접미사를 붙여 실제 화면 파일로 바꾸는 것 |  |
| 319 | `back` | [[para/areas/concept/back/web-application-server\|web-application-server]] | 요청을 받아 내 코드를 실행해 동적 응답을 만드는 서버. 실행 주인이 서버로 넘어감 |  |
| 320 | `back` | [[para/areas/concept/back/web-component\|web-component]] | 컨테이너가 직접 생성해 호출하는 서버측 부품 묶음. 리스너 필터 서블릿 셋 |  |
| 321 | `back` | [[para/areas/concept/back/web-xml\|web-xml]] | 어떤 클래스를 어떤 URL 로 부를지 적어 컨테이너가 기동 때 읽는 설정 파일 |  |
| 322 | `back` | [[para/areas/concept/back/webhook\|webhook]] | 사건이 난 쪽이 미리 등록된 URL 로 HTTP 요청을 보내 알리는 연동 방식. 폴링의 반대 |  |
| 323 | `back` | [[para/areas/concept/back/wildcard-type\|wildcard-type]] | 제네릭이 상속을 타지 않는 벽을 뚫으려 타입 인자 자리에 범위를 적는 문법 |  |
| 324 | `back` | [[para/areas/concept/back/wrapper-class\|wrapper-class]] | 기본 타입 값 하나를 객체로 감싸 객체를 요구하는 자리에 넣게 해 주는 클래스 |  |
| 325 | `db` | [[para/areas/concept/db/aggregate-function\|aggregate-function]] | 여러 행을 값 하나로 접는 SQL 함수. NULL 은 세지 않는다 |  |
| 326 | `db` | [[para/areas/concept/db/change-data-capture\|change-data-capture]] | DB가 남기는 binlog를 읽어 변경을 스트림으로 따라가는 동기화 방식 |  |
| 327 | `db` | [[para/areas/concept/db/data-modeling\|data-modeling]] | 무엇을 저장할지 엔티티와 관계로 그려 중복 없는 표 구조를 만드는 일 |  |
| 328 | `db` | [[para/areas/concept/db/database-index\|database-index]] | 검색 조건 컬럼을 미리 정렬해 따로 들고 조회를 빠르게 하는 구조 |  |
| 329 | `db` | [[para/areas/concept/db/database-lock\|database-lock]] | 같은 데이터를 동시에 만지는 트랜잭션의 순서를 강제하는 장치 |  |
| 330 | `db` | [[para/areas/concept/db/database-migration\|database-migration]] | 돌고 있는 DB를 계속 바뀌는 채로 다른 곳으로 옮기는 일 |  |
| 331 | `db` | [[para/areas/concept/db/database-partitioning\|database-partitioning]] | 한 테이블을 같은 인스턴스 안의 여러 저장 단위로 나누되 하나로 보이게 하는 DB 내부 최적화 |  |
| 332 | `db` | [[para/areas/concept/db/database-schema\|database-schema]] | 테이블을 담는 이름공간과 그 인코딩·정렬 기본값 |  |
| 333 | `db` | [[para/areas/concept/db/database-sharding\|database-sharding]] | 데이터를 여러 인스턴스에 나눠 담아 단일 서버 한계를 넘는 수평 확장. 라우팅이 설계의 핵심 |  |
| 334 | `db` | [[para/areas/concept/db/database-user\|database-user]] | 접속 자격과 접속 후 권한을 따로 정하는 계정 체계 |  |
| 335 | `db` | [[para/areas/concept/db/db-normalization\|db-normalization]] | 중복을 없애려고 테이블을 논리 단위로 쪼개고 외래키로 잇는 설계 원칙 |  |
| 336 | `db` | [[para/areas/concept/db/ddl\|ddl]] | 값이 아니라 값이 들어갈 틀(DB 객체)을 만들고 고치는 SQL 부류 |  |
| 337 | `db` | [[para/areas/concept/db/derived-predicate\|derived-predicate]] | 새 개념을 저장하지 않고 기존 컬럼 조합식으로 정의하는 것. 원장 이원화·migration 파급을 막는다 · 숨김 칸 대신 「안 놓임」 |  |
| 338 | `db` | [[para/areas/concept/db/dml\|dml]] | 틀이 아니라 그 안에 든 값을 넣고 고치고 지우는 SQL 부류 |  |
| 339 | `db` | [[para/areas/concept/db/dql\|dql]] | 테이블에서 원하는 행과 컬럼을 골라 읽어 오는 select 계열 SQL |  |
| 340 | `db` | [[para/areas/concept/db/elasticsearch\|elasticsearch]] | 모든 단어를 미리 색인해 두고 색인만 뒤지는 검색 전용 저장소 |  |
| 341 | `db` | [[para/areas/concept/db/foreign-key\|foreign-key]] | 한 테이블의 값이 다른 테이블의 실재하는 행을 가리키도록 양방향으로 검사하는 제약 |  |
| 342 | `db` | [[para/areas/concept/db/functional-dependency\|functional-dependency]] | A가 정해지면 B도 하나로 정해지는 관계. 정규화가 떼어낼 대상을 찾는 잣대 |  |
| 343 | `db` | [[para/areas/concept/db/identifying-relationship\|identifying-relationship]] | 부모 키를 자식 기본키에 넣는지 외래키로만 두는지의 선택과 그 종속 강도 |  |
| 344 | `db` | [[para/areas/concept/db/medallion-architecture\|medallion-architecture]] | 원천 데이터를 브론즈·실버·골드 레이어로 통과시키며 구조와 품질을 점진적으로 높이는 설계 패턴 |  |
| 345 | `db` | [[para/areas/concept/db/point-in-time-recovery\|point-in-time-recovery]] | 전체 사본 하나와 그 뒤 변경 로그를 함께 보관해 원하는 시점까지만 재생해 복원하는 것 |  |
| 346 | `db` | [[para/areas/concept/db/primary-key\|primary-key]] | 행을 구분하려 고른 컬럼 그리고 슈퍼키 후보키 대체키로 갈리는 층 |  |
| 347 | `db` | [[para/areas/concept/db/replication-slot\|replication-slot]] | 받는 쪽이 어디까지 가져갔는지를 원본이 기억하게 해 로그가 먼저 지워지지 않게 하는 표식 |  |
| 348 | `db` | [[para/areas/concept/db/search-index\|search-index]] | 원본과 별도로 두어 키워드로 문서를 빨리 찾게 하는 색인 구조 |  |
| 349 | `db` | [[para/areas/concept/db/sql-data-type\|sql-data-type]] | 컬럼 하나가 어떤 값을 얼마만큼 담을 수 있는지 서버에 선언해 두는 것 |  |
| 350 | `db` | [[para/areas/concept/db/sql-date-function\|sql-date-function]] | 날짜를 서버 쪽에서 읽고 꺼내고 옮기고 재고 형식을 바꾸는 함수들 |  |
| 351 | `db` | [[para/areas/concept/db/sql-join\|sql-join]] | 여러 테이블의 행을 짝지어 한 행으로 잇는 것. 쪼갠 테이블을 다시 붙인다 |  |
| 352 | `db` | [[para/areas/concept/db/sql-like\|sql-like]] | 문자열을 정확히 같은가가 아니라 이런 모양인가로 비교하는 연산자 |  |
| 353 | `db` | [[para/areas/concept/db/sql-null\|sql-null]] | 컬럼마다 값 없음을 허용할지와 값을 생략하면 무엇이 들어갈지를 정하는 것 |  |
| 354 | `db` | [[para/areas/concept/db/sql-operator\|sql-operator]] | where 조건 하나를 만들어 내는 비교·논리·범위 기호들 |  |
| 355 | `db` | [[para/areas/concept/db/sql-set-operation\|sql-set-operation]] | 조회 결과 두 개를 위아래로 합치거나 서로 빼서 하나로 만드는 것 |  |
| 356 | `db` | [[para/areas/concept/db/surrogate-key\|surrogate-key]] | 몇 번째인가가 아니라 몇 번인가를 데이터가 필드로 들고 있게 하는 것 |  |
| 357 | `db` | [[para/areas/concept/db/temporal-table\|temporal-table]] | 관계를 유효 기간 행으로 저장하고 겹침을 DB EXCLUDE 제약으로 막는 이력 원장 설계 |  |
| 358 | `db` | [[para/areas/concept/db/transaction\|transaction]] | 여러 문장을 전부 되거나 전부 안 되게 묶는 단위와 autocommit 경계 설정 |  |
| 359 | `db` | [[para/areas/concept/db/unique-key\|unique-key]] | 기본키가 아니면서 값 중복을 막아야 하는 컬럼에 거는 유일성 제약 |  |
| 360 | `db` | [[para/areas/concept/db/write-ahead-logging\|write-ahead-logging]] | 변경을 원본 대신 로그 파일에 먼저 써 두는 방식. 최신이 main 이 아니라 -wal 에 있을 수 있다 |  |
| 361 | `infra` | [[para/areas/concept/infra/build\|build]] | 소스에서 배포 산출물이 나오기까지의 컴파일·의존성·테스트 단계 전체와 그걸 명령으로 묶는 도구 |  |
| 362 | `infra` | [[para/areas/concept/infra/ci-cd\|ci-cd]] | 푸시 한 번으로 빌드부터 배포까지 잇는 GitHub Actions 자동화 절차 |  |
| 363 | `infra` | [[para/areas/concept/infra/cold-start\|cold-start]] | 준비된 상태 없이 시작한 실행이 준비 비용부터 다시 치르는 문제 |  |
| 364 | `infra` | [[para/areas/concept/infra/code-signing\|code-signing]] | 실행 파일에 발행자 서명을 붙여 OS 실행 방어막(SmartScreen·SAC·Gatekeeper)을 넘는 것 |  |
| 365 | `infra` | [[para/areas/concept/infra/container\|container]] | 한 커널 위에서 게스트 OS 없이 격리돼 도는 프로세스 실행 단위 |  |
| 366 | `infra` | [[para/areas/concept/infra/data-pipeline\|data-pipeline]] | 한 저장소를 주기적으로 읽어 다듬고 다른 저장소로 옮기는 장치 |  |
| 367 | `infra` | [[para/areas/concept/infra/distributed-lock\|distributed-lock]] | 여러 프로세스·서버가 외부 공통 저장소에서 처리 권한을 조정해 공유 자원 동시 진입을 막는 락 |  |
| 368 | `infra` | [[para/areas/concept/infra/distributed-processing\|distributed-processing]] | 데이터와 처리를 여러 노드에 나눠 처리량을 올리고 일관성을 내주는 방식 |  |
| 369 | `infra` | [[para/areas/concept/infra/git\|git]] | 변경마다 식별자를 붙여 어느 시점으로든 되돌아갈 수 있게 하는 형상관리 도구 |  |
| 370 | `infra` | [[para/areas/concept/infra/gradle\|gradle]] | 컴파일·테스트·산출물 묶기를 태스크로 나눠 명령 하나로 부르는 빌드 도구 |  |
| 371 | `infra` | [[para/areas/concept/infra/infrastructure-as-code\|infrastructure-as-code]] | 서버·네트워크를 클릭 대신 파일로 선언해 만드는 방식 (Terraform) |  |
| 372 | `infra` | [[para/areas/concept/infra/kubernetes-workload\|kubernetes-workload]] | 버전 전환·개수 유지·실행을 나눠 맡은 세 층의 배포 리소스 · 스케줄은 사용량이 아니라 requests 합으로 |  |
| 373 | `infra` | [[para/areas/concept/infra/kubernetes\|kubernetes]] | 컨테이너를 여러 서버에 걸쳐 자동 배포·확장·관리하는 플랫폼 |  |
| 374 | `infra` | [[para/areas/concept/infra/little-law\|little-law]] | 처리량 = 동시 처리 수 ÷ 처리 시간 이라는 큐잉이론 공식 |  |
| 375 | `infra` | [[para/areas/concept/infra/load-balancer\|load-balancer]] | 여러 서버에 요청을 나눠 보내 부하를 분산하는 장치 |  |
| 376 | `infra` | [[para/areas/concept/infra/message-broker\|message-broker]] | 송수신 사이에 저장소를 둬 비동기로 주고받는 발행-구독 |  |
| 377 | `infra` | [[para/areas/concept/infra/metric-type\|metric-type]] | 지표를 Counter·Gauge·Histogram 으로 나눠 읽는 법을 정함 |  |
| 378 | `infra` | [[para/areas/concept/infra/microservice-architecture\|microservice-architecture]] | 배포 단위를 하나로 둘지 작은 서비스 여럿으로 쪼갤지의 선택 |  |
| 379 | `infra` | [[para/areas/concept/infra/monitoring\|monitoring]] | 수집·저장·시각화·알림으로 돌아가는 것을 밖에서 보는 일 |  |
| 380 | `infra` | [[para/areas/concept/infra/npm\|npm]] | 자바스크립트 의존성·개발서버·번들을 Node 위에서 다루는 도구 |  |
| 381 | `infra` | [[para/areas/concept/infra/object-storage\|object-storage]] | 파일을 경로가 아닌 키로 찾는 객체로 저장하고 HTTP 로 접근 |  |
| 382 | `infra` | [[para/areas/concept/infra/remote-repository\|remote-repository]] | 호스팅서버에 둔 git 저장소와 clone·push·pull 로 주고받기 |  |
| 383 | `infra` | [[para/areas/concept/infra/reverse-proxy\|reverse-proxy]] | 바깥 요청을 먼저 받아 도메인·SSL 을 정리하고 내부로 넘기는 서버 |  |
| 384 | `infra` | [[para/areas/concept/infra/staging-area\|staging-area]] | 다음 커밋에 담을 파일을 미리 등록해 두는 중간 자리 |  |
| 385 | `infra` | [[para/areas/concept/infra/web-application-deployment\|web-application-deployment]] | 코드를 실행하는 게 아니라 돌고 있는 서버가 찾아갈 자리에 war 를 놓는 일 |  |
| 386 | `infra` | [[para/areas/concept/infra/zero-downtime-deployment\|zero-downtime-deployment]] | 새 버전을 옆에 띄워 두고 준비되면 트래픽만 돌려 빈 시간을 없애는 배포 |  |
| 387 | `ai` | [[para/areas/concept/ai/ai-agent\|ai-agent]] | 모델이 문장만 내놓는 데서 그치지 않고 툴을 호출해 실제 동작을 일으키게 만드는 구조 |  |
| 388 | `ai` | [[para/areas/concept/ai/architectural-drift-prevention\|architectural-drift-prevention]] | 개별 변경은 정상이어도 코드베이스가 합의한 설계에서 멀어지는 것을 막는 규율 |  |
| 389 | `ai` | [[para/areas/concept/ai/data-fabric\|data-fabric]] | 여러 시스템에 흩어진 데이터를 공통 의미·메타데이터·접근 규칙으로 묶어 일관되게 제공하는 데이터 운영 구조 |  |
| 390 | `ai` | [[para/areas/concept/ai/deterministic-first-ai-enrichment\|deterministic-first-ai-enrichment]] | 파서·규칙으로 확인 가능한 구조를 먼저 뽑고 해석 작업에만 AI 를 후속 적용하는 투패스 처리 |  |
| 391 | `back` | [[para/areas/concept/back/refresh-token-rotation\|refresh-token-rotation]] | 갱신할 때마다 이전 리프레시 토큰이 무효가 되어 같은 인증을 두 곳이 나눠 쓸 수 없는 방식 |  |
| 392 | `infra` | [[para/areas/concept/infra/build-flavor\|build-flavor]] | 코드 한 벌에서 설정만 바꿔 이름·식별자·주소가 다른 앱 여러 개를 굽는 것. 식별자는 저장소 열쇠 |  |
| 393 | `back` | [[para/areas/concept/back/runtime-profile-gating\|runtime-profile-gating]] | 실행 프로파일로 기능을 가르되 존재·권한·개발 지름길을 한 게이트에 묶지 않는 것 |  |
| 394 | `db` | [[para/areas/concept/db/seed-data\|seed-data]] | 제품 카탈로그·예시 조직·실제 조직을 층으로 나눠 빈 DB 를 채우고, 가드된 도구는 dump 로 운영에 옮긴다 |  |
| 395 | `ai` | [[para/areas/concept/ai/engineering-governance\|engineering-governance]] | 조직의 아키텍처 결정을 기계가 읽게 구조화해 생성·검토·병합에서 집행하는 계층 |  |
| 396 | `ai` | [[para/areas/concept/ai/entity-resolution\|entity-resolution]] | 다른 이름·레코드가 현실의 같은 개체인지 판별해 하나의 표준 식별자로 잇는 과정 |  |
| 397 | `ai` | [[para/areas/concept/ai/human-in-the-loop\|human-in-the-loop]] | 자동화를 위험한 자리에서 멈춰 사람 승인을 기다렸다가 그 지점부터 재개하는 것 |  |
| 398 | `ai` | [[para/areas/concept/ai/knowledge-graph-assisted-retrieval\|knowledge-graph-assisted-retrieval]] | 그래프로 관련 개체·관계를 먼저 좁히고 그 결과가 가리키는 원문만 후속 처리에 쓰는 검색 |  |
| 399 | `ai` | [[para/areas/concept/ai/llm-text-watermarking\|llm-text-watermarking]] | 토큰 확률 분포에 비밀 편향을 심어 생성 출처를 통계적으로 검출하는 기법 |  |
| 400 | `ai` | [[para/areas/concept/ai/llm-wiki\|llm-wiki]] | 에이전트가 원료를 기존 지식과 병합하며 목차·색인을 갱신하는 파일 기반 지식 관리 패턴 |  |
| 401 | `ai` | [[para/areas/concept/ai/loop-engineering\|loop-engineering]] | 목표 달성까지 발견·계획·실행·검증을 반복하는 외부 제어 루프 설계. 종료 조건의 기계 판정이 핵심 |  |
| 402 | `ai` | [[para/areas/concept/ai/mrtr\|mrtr]] | 서버가 역호출 대신 정보 필요 응답을 주고 재요청받는 패턴 |  |
| 403 | `ai` | [[para/areas/concept/ai/prompt-injection\|prompt-injection]] | 프롬프트에 실린 데이터가 명령으로 읽히는 위험. 문구가 아니라 실행권 격리·경로 분리로 막는다 |  |
| 404 | `ai` | [[para/areas/concept/ai/purposeful-knowledge-capture\|purposeful-knowledge-capture]] | 자료 저장 시 수집 이유·관계·기대 활용처를 함께 기록하는 수집 방식 |  |
| 405 | `ai` | [[para/areas/concept/ai/react-agent-loop\|react-agent-loop]] | 모델 판단→도구 실행→관찰을 반복해 정보를 모으고, 도구 요청이 없으면 끝나는 에이전트 실행 구조 |  |
| 406 | `ai` | [[para/areas/concept/ai/request-context\|request-context]] | 한 요청을 실행하는 구성 요소들이 사용자·테넌트 같은 런타임 값을 공유하는 요청 범위 컨테이너 |  |
| 407 | `ai` | [[para/areas/concept/ai/semantic-search\|semantic-search]] | 단어 일치가 아니라 임베딩 벡터의 의미 유사도로 결과를 찾는 검색 |  |
| 408 | `ai` | [[para/areas/concept/ai/text-embedding\|text-embedding]] | 텍스트를 의미 관계를 비교할 수 있는 수치 벡터로 바꾼 표현 |  |
| 409 | `ai` | [[para/areas/concept/ai/workflow-orchestration\|workflow-orchestration]] | 작업을 함수 호출이 아니라 단계로 선언해 이음매와 상태를 밖에 드러내는 것 |  |
| 410 | `front` | [[para/areas/concept/front/html-form\|html-form]] | 사용자 입력에 이름표를 달아 한 URL로 묶어 보내는 브라우저 표준 장치 |  |
| 411 | `front` | [[para/areas/concept/front/script-loading\|script-loading]] | 브라우저가 script 태그를 만나면 멈추고 실행하는 순서와 배치 문제 |  |
| 412 | `pm` | [[para/areas/concept/pm/gamification\|gamification]] | 게임이 아닌 일에 재화·진행도·보상·실패조건을 붙여 다시 열게 만드는 설계 |  |
| 413 | `pm` | [[para/areas/concept/pm/para-method\|para-method]] | 정보를 주제가 아니라 행동과의 거리로 프로젝트·영역·자원·아카이브에 나누는 정리법 |  |
| 414 | `qa` | [[para/areas/concept/qa/performance-testing\|performance-testing]] | 얼마나 견디는지 재는 것 정상 성능 확인과 무너지는 지점 찾기 |  |
| 415 | `front` | [[para/areas/concept/front/viewport-aware-overlay\|viewport-aware-overlay]] | 트리거 기준 남은 자리로 오버레이의 열 방향과 최대 높이를 정해 화면 밖으로 안 나가게 하는 배치 |  |
| 416 | `back` | [[para/areas/concept/back/field-level-visibility\|field-level-visibility]] | 한 리소스에서 자격 없는 필드만 비워 보내고 이력·감사는 403 으로 가르는 부분 인가 응답 |  |
| 417 | `ai` | [[para/areas/concept/ai/strict-json-schema-output\|strict-json-schema-output]] | LLM 구조화 출력이 받는 스키마 규격 — 모든 object 에 additionalProperties:false + 전 키 required. 대역 테스트로는 위반을 못 본다 |  |
| 418 | `ai` | [[para/areas/concept/ai/tool-allowlist-by-phase\|tool-allowlist-by-phase]] | 에이전트가 볼 수 있는 것을 프롬프트가 아니라 단계별 도구 목록(enabled_tools)으로 고정하는 것 |  |
| 419 | `back` | [[para/areas/concept/back/resource-scoped-token\|resource-scoped-token]] | 리소스 하나에 묶인 단명 토큰 — 세션 행 · 원문 컬럼 · allowlist 표면 · 폐기=행 삭제 · 재시도는 재발급 |  |
| 420 | `front` | [[para/areas/concept/front/portal-inside-scroll-lock\|portal-inside-scroll-lock]] | 모달의 스크롤 잠금이 body 로 포탈된 팝오버의 휠을 막는 것. 포탈 컨테이너를 모달 안으로 |  |
| 421 | `ai` | [[para/areas/concept/ai/nondeterministic-stt-output\|nondeterministic-stt-output]] | 같은 오디오도 STT 결과가 매번 조금 다르다 — 결정성 전제 테스트 금지 · 전사 멈춤은 입력 레벨부터 |  |
| 422 | `cs` | [[para/areas/concept/cs/delegated-authorization\|delegated-authorization]] | 사용자 대신 실행하는 주체와 하위 호출에서도 자원·행위의 허용 범위를 확인하고 추적하는 권한 관리 |  |
| 423 | `ai` | [[para/areas/concept/ai/model-routing\|model-routing]] | 작업의 품질·지연·비용 요구에 맞춰 요청을 처리할 모델을 선택하는 구조 |  |
| 424 | `ai` | [[para/areas/concept/ai/ai-asset-inventory\|ai-asset-inventory]] | 조직의 AI 자산을 중앙에서 식별하고 등록 검증·사용 권한 관리로 연결하는 목록 |  |
| 425 | `ai` | [[para/areas/concept/ai/executable-task-context\|executable-task-context]] | 목적·변경 대상·제약·산출물·적용 기준·완료 조건을 연결해 AI가 수행할 작업을 구성하는 것 |  |
| 426 | `cs` | [[para/areas/concept/cs/artifact-traceability\|artifact-traceability]] | 요구·설계·코드·테스트의 관계와 버전을 따라 변경 대상과 검증 근거를 확인하는 성질 |  |
| 427 | `back` | [[para/areas/concept/back/websocket-relay\|websocket-relay]] | 서버가 외부 실시간 세션을 소유하고 브라우저와는 역할(upstream/subscribe) 선언한 WS 하나로 말하는 중계 |  |
| 428 | `ai` | [[para/areas/concept/ai/two-pass-transcription\|two-pass-transcription]] | 실시간 전사는 화면용, 종료 뒤 음원 전체를 비동기 재전사(화자 분리)해 원문을 갈아 끼우는 2-pass |  |
| 429 | `back` | [[para/areas/concept/back/no-silent-fallback\|no-silent-fallback]] | 외부 단계 실패를 더 나쁜 입력으로 이어 가지 않고 failed 상태·사람 말 사유·재시도 경로로 드러내기 |  |
| 430 | `ai` | [[para/areas/concept/ai/evidence-binding\|evidence-binding]] | LLM 정리 줄마다 원문 구간을 붙이고 실재하는지만 검증(범위는 적재 전체), 화면은 겹치는 줄로 점프 |  |
| 431 | `ai` | [[para/areas/concept/ai/transcript-segmentation\|transcript-segmentation]] | 전사 토큰을 화자·침묵·시간·글자 상한과 문장 끝으로 자르는 블록 경계 규칙, 토큰 경계에서만 |  |
| 432 | `ai` | [[para/areas/concept/ai/synthesis-rewrite\|synthesis-rewrite]] | 사람 메모·AI 요약·전사를 재료로 회의록 한 벌을 처음부터 새로 짓는 합성 — 구조 보존 검사 없음 |  |
| 433 | `back` | [[para/areas/concept/back/system-actor\|system-actor]] | 파생 요청의 주체를 사람이 아닌 system:<출처> 로 두고 사람은 promoted_by·cc 로 남겨 권한 예외를 없앰 |  |
| 434 | `cs` | [[para/areas/concept/cs/cosine-similarity\|cosine-similarity]] | 두 벡터의 길이를 지우고 방향만 비교해 유사도를 내는 척도 | 백필 |
| 435 | `ai` | [[para/areas/concept/ai/tokenization\|tokenization]] | 텍스트를 모델이 다룰 처리 단위로 쪼개는 것. 어휘 크기가 출력층과 과금 단위를 정한다 | 백필 |
| 436 | `ai` | [[para/areas/concept/ai/text-vectorization\|text-vectorization]] | 텍스트를 계산 가능한 수치 표현으로 바꾸는 과정 전체. 임베딩은 그 한 갈래 | 백필 |
| 437 | `ai` | [[para/areas/concept/ai/tf-idf\|tf-idf]] | 흔한 단어를 깎고 그 문서에만 잦은 단어를 올려 어휘 겹침을 재는 희소 벡터 기준선 | 백필 |
| 438 | `ai` | [[para/areas/concept/ai/ai-ready-data\|ai-ready-data]] | 정해진 AI 작업의 요구를 충족하도록 품질·구조·맥락·권한·접근성을 갖춘 데이터 | 백필 |
| 439 | `ai` | [[para/areas/concept/ai/language-model\|language-model]] | 언어의 통계 정보를 인코딩해 다음 토큰의 확률분포를 내는 모델. 생성과 채점이 같은 일이 된다 |  |
| 440 | `ai` | [[para/areas/concept/ai/masked-language-model\|masked-language-model]] | 앞뒤 문맥을 모두 보고 가려진 토큰을 맞히는 학습. 이해·분류·임베딩 쪽에 남았다 |  |
| 441 | `ai` | [[para/areas/concept/ai/autoregressive-language-model\|autoregressive-language-model]] | 앞만 보고 다음 토큰 하나를 맞히는 학습. 학습 목표와 사용 방식이 같아 생성의 주류가 됐다 |  |
| 442 | `ai` | [[para/areas/concept/ai/self-supervised-learning\|self-supervised-learning]] | 사람이 라벨을 달지 않고 데이터의 일부를 가려 정답을 만드는 학습. 병목을 라벨링에서 컴퓨팅으로 옮겼다 |  |
| 443 | `ai` | [[para/areas/concept/ai/perplexity\|perplexity]] | 다음 토큰을 평균 몇 개 중에서 헷갈리는가. 모델 단계의 자동 지표이지 제품 품질은 아니다 |  |
| 444 | `ai` | [[para/areas/concept/ai/distributional-hypothesis\|distributional-hypothesis]] | 비슷한 문맥에 나오는 단어는 뜻도 비슷하다는 가설. 임베딩의 근거이자 반의어가 가까운 이유 |  |
| 445 | `ai` | [[para/areas/concept/ai/foundation-model\|foundation-model]] | 작업에 매이지 않은 범용 기반 모델. 작업마다 학습하는 대신 적응 기법을 얹어 쓴다 |  |
| 446 | `ai` | [[para/areas/concept/ai/multimodal-model\|multimodal-model]] | 둘 이상의 데이터 형태를 다루는 모델. 텍스트로 옮겨 적으면 사라지는 정보가 이유다 |  |
| 447 | `ai` | [[para/areas/concept/ai/contrastive-learning\|contrastive-learning]] | 맞는 쌍은 당기고 어긋난 쌍은 미는 학습. 형태가 다른 데이터를 한 벡터 공간에 놓는다 |  |
| 448 | `ai` | [[para/areas/concept/ai/model-training-stages\|model-training-stages]] | 사전학습→사후학습→파인튜닝→프롬프트의 순서. 기법이 아니라 주체와 목적으로 가른다 |  |
| 449 | `ai` | [[para/areas/concept/ai/prompt-engineering\|prompt-engineering]] | 가중치를 안 바꾸고 입력만으로 동작을 끌어내는 것. 버전과 회귀 테스트가 붙는 개발 대상이다 |  |
| 450 | `ai` | [[para/areas/concept/ai/retrieval-augmented-generation\|retrieval-augmented-generation]] | 모델 밖 지식을 검색해 프롬프트에 붙이는 것. 근거를 들고 있어 출처를 달 수 있다 |  |
| 451 | `ai` | [[para/areas/concept/ai/fine-tuning\|fine-tuning]] | 출시 모델의 가중치를 우리 문제에 맞춰 추가 학습하는 것. 아는 것이 아니라 행동을 바꾼다 |  |
| 452 | `ai` | [[para/areas/concept/ai/llm-as-judge\|llm-as-judge]] | 루브릭→사람 채점→일치율 검증을 거친 뒤에야 모델에게 채점을 맡기는 것. 순서가 곧 규칙 |  |
| 453 | `ai` | [[para/areas/concept/ai/golden-set-regression\|golden-set-regression]] | 사람이 채점한 기준 묶음을 고정해 모델·프롬프트·인덱스가 바뀔 때마다 다시 돌리는 검증 |  |
| 454 | `ai` | [[para/areas/concept/ai/inference-optimization\|inference-optimization]] | 요청마다 나가는 추론 비용과 시간을 줄이는 기법들. 양자화·증류는 품질을 대가로 낸다 |  |
| 455 | `ai` | [[para/areas/concept/ai/inference-latency-metrics\|inference-latency-metrics]] | 지연을 첫 토큰(TTFT)과 토큰당(TPOT)으로 쪼개 재는 것. 합치면 처방이 안 나온다 |  |
| 456 | `ai` | [[para/areas/concept/ai/silent-model-degradation\|silent-model-degradation]] | 코드를 안 고쳐도 모델·입력 분포·법규가 움직여 에러 없이 품질만 떨어지는 것. 로그는 소급 불가 |  |
| 457 | `cs` | [[para/areas/concept/cs/zipf-law\|zipf-law]] | 빈도 순위에 반비례하는 분포. 상위 소수가 건수를 차지하고 종류는 꼬리에 산다 |  |
| 458 | `pm` | [[para/areas/concept/pm/ai-product-defensibility\|ai-product-defensibility]] | 기술력·데이터·유통력 중 무엇으로 복제를 막을 것인가. 지속 기간이 셋 다 다르다 |  |
| 459 | `pm` | [[para/areas/concept/pm/data-flywheel\|data-flywheel]] | 쓸수록 데이터가 쌓이고 제품이 좋아져 더 쓰게 되는 순환. 반영 경로가 없으면 안 돈다 |  |
| 460 | `pm` | [[para/areas/concept/pm/ai-role-taxonomy\|ai-role-taxonomy]] | 핵심/보완·반응/선제·동적/정적 세 축. 같은 모델도 놓인 자리가 요구 정확도를 정한다 |  |
| 461 | `pm` | [[para/areas/concept/pm/launch-criteria\|launch-criteria]] | 무엇을 재고 얼마면 출시인가를 착수 전에 숫자로 긋는 것. 품질·비용·지연은 맞바꾼다 |  |
| 462 | `front` | [[para/areas/concept/front/stale-while-revalidate\|stale-while-revalidate]] | 재진입 때 받아 둔 화면을 먼저 보이고 뒤에서 갱신. 세대 토큰·기억한 권한으로 명령 안 열기 |  |
| 463 | `infra` | [[para/areas/concept/infra/shared-session-storage\|shared-session-storage]] | 여러 파드가 이어 쓰는 세션은 공유 저장소에. 파드 로컬이면 resume 이 즉시 실패, 폴백은 안전장치 |  |
| 464 | `front` | [[para/areas/concept/front/css-specificity\|css-specificity]] | 명시도가 높은 규칙이 이기고 동률이면 뒤가 이긴다. 덮어쓰기가 빠진 상태 조합에서 옛 색이 샌다 |  |
| 465 | `front` | [[para/areas/concept/front/server-authoritative-transition\|server-authoritative-transition]] | 상태 전이 UI 는 서버 허용표를 비추기만. 조건부 막힘은 미리 막지 않고 서버 거절 문장을 보인다 |  |
| 466 | `front` | [[para/areas/concept/front/webview-attachment-download\|webview-attachment-download]] | 웹뷰가 첨부 헤더를 안 보고 창에 그리면, 셸이 요청 단계에서 가로채 쿠키를 실어 직접 받는다 |  |
| 467 | `design` | [[para/areas/concept/design/wireframe\|wireframe]] | 시각 값을 빼고 구역 배치만 그린 화면 뼈대. 세부 질문을 구조 질문으로 끌어올린다 |  |
| 468 | `back` | [[para/areas/concept/back/conversation-grain\|conversation-grain]] | 메일은 한 통이 카드 하나(건), 채팅은 방 하나가 카드 하나(흐름). 판단 단위도 흐름이 맞다 |  |
| 469 | `infra` | [[para/areas/concept/infra/outbound-event-connection\|outbound-event-connection]] | 상대가 우리 URL 을 부르지 않고 우리가 연결을 열어 받는 실시간 수신. 대가는 연결 단일 소유·토큰 경합 |  |
| 470 | `back` | [[para/areas/concept/back/oauth-state-parameter\|oauth-state-parameter]] | 동의 URL 에 일회용 state 를 실어 콜백이 회원을 찾는다. 쿠키 없는 외부 브라우저에서도 잇는 끈 |  |
| 471 | `back` | [[para/areas/concept/back/per-user-fanout\|per-user-fanout]] | 이벤트를 구독자마다 저장하고, 구독은 그 사람 토큰으로 접근을 확인할 때만 만든다 |  |
| 472 | `back` | [[para/areas/concept/back/ssrf-guarded-proxy\|ssrf-guarded-proxy]] | 원격 이미지를 서버가 대신 받되 내부 주소를 홉마다 거절하는 프록시 |  |
| 473 | `back` | [[para/areas/concept/back/attachment-relay\|attachment-relay]] | 첨부를 복사하지 않고 원본을 가리켰다 열 때 흘려보낸다. 만료되는 원본만 즉시 저장 |  |
| 474 | `back` | [[para/areas/concept/back/external-api-error-classification\|external-api-error-classification]] | 끊기는 401·invalid_grant 에만. 403 은 속도 제한·자원 권한일 수 있어 폐기가 아니다 |  |
| 475 | `infra` | [[para/areas/concept/infra/dev-prod-parity\|dev-prod-parity]] | 로컬에서 단순화한 스킴·자격이 결함이 숨는 자리. 못 줄인 차이는 운영 조건으로 실물 1회 |  |
| 476 | `cs` | [[para/areas/concept/cs/argv-length-limit\|argv-length-limit]] | 실행 인자 한 칸은 128KiB 한도가 있다. 크기를 모르는 입력은 stdin 으로, 되돌이는 이중 실행을 부른다 |  |
| 477 | `ai` | [[para/areas/concept/ai/context-catalog-injection\|context-catalog-injection]] | 테이블 없이 호출 때 DB 를 조회해 조직 이름 목록을 프롬프트에 싣기. 세션 첫 턴·새 세션에만 |  |
| 478 | `ai` | [[para/areas/concept/ai/transcript-term-correction\|transcript-term-correction]] | STT 오인식을 이름 목록으로 고르고(등급) 다시 쓰기. 바꾼 쌍은 표로, 안 돎(null)과 0건([])을 가른다 |  |
| 479 | `ai` | [[para/areas/concept/ai/proposal-revision\|proposal-revision]] | 승인 대기 초안을 같은 카드의 다음 회차로 고친다. 누가 고치든 같은 수정 · 바뀐 칸만 덮기 |  |
| 480 | `back` | [[para/areas/concept/back/job-lease\|job-lease]] | 워커가 집은 작업의 점유 기한. 바닥 = 최대 호출 수 × timeout, 나머지는 heartbeat |  |
| 481 | `db` | [[para/areas/concept/db/online-schema-change\|online-schema-change]] | 운영 표 변경을 칸(트랜잭션) → 이미지 → 인덱스(CONCURRENTLY)로 가르고 무효 인덱스를 본다 |  |
| 482 | `db` | [[para/areas/concept/db/listen-notify\|listen-notify]] | 저장과 같은 트랜잭션에서 내는 DB 알림. 커밋돼야 나가고 보관이 없어 페이로드는 id 만 |  |
| 483 | `back` | [[para/areas/concept/back/relationship-based-notification\|relationship-based-notification]] | 알림 여부를 사건 × 받는 사람 관계 표로. 원칙 셋 · 우선순위 하나 · 만들 때 설정으로 거름 · 행 id 시험 |  |
| 484 | `back` | [[para/areas/concept/back/own-message-flag\|own-message-flag]] | 「내가 보낸 줄」 을 수집 때 원천별 재료로 판정해 칸 하나에. 표시 이름이 id 를 덮으면 조용히 0 |  |
| 485 | `front` | [[para/areas/concept/front/desktop-native-notification\|desktop-native-notification]] | 웹이 받고 셸이 OS 알림 API 로 직접 띄움. 공식 플러그인의 데스크톱 한계 · 권한 · 클릭 보관 |  |
| 486 | `design` | [[para/areas/concept/design/notification-coalescing\|notification-coalescing]] | OS 배너 줄이기 — 보고 있으면 생략 · 합친 줄은 처음만 · 창·문턱 묶음 「새 알림 N건」 |  |
| 487 | `qa` | [[para/areas/concept/qa/dependency-upgrade-regression\|dependency-upgrade-regression]] | 의존성 올림이 시험 밖 실행 동작을 바꾼다. 움직인 범위를 세고 회귀는 diff 전수로 하나로 좁힌다 |  |
| 488 | `qa` | [[para/areas/concept/qa/schema-parity-test\|schema-parity-test]] | 모델 · 처음 까는 SQL · 운영 ALTER 사본의 어긋남을 구조 시험이 대조. 칸 추가는 두 곳 |  |
| 489 | `pm` | [[para/areas/concept/pm/structured-work-as-primary-data\|structured-work-as-primary-data]] | 메모를 보고 사람이 넣은 작업 목록(동선)이 메인, 메모는 참고 원문. 바뀌면 메모가 아니라 작업을 고친다 |  |
| 490 | `cs` | [[para/areas/concept/cs/no-inference-from-free-text\|no-inference-from-free-text]] | 자유 메모의 습관 양식을 잘라 읽거나 글자 일치로 짐작하지 않는다. 구조 값은 원천 구조 필드에서만 |  |
| 491 | `db` | [[para/areas/concept/db/as-of-visibility\|as-of-visibility]] | 그 시각에 이미 있던 데이터만 보인다. 사후 스냅샷을 시작 시드로 쓰면 미래 정보가 샌다 |  |
| 492 | `back` | [[para/areas/concept/back/public-vs-internal-api\|public-vs-internal-api]] | 벤더 연동은 공개 API 쓰기 범위로만, 웹앱 내부 API(HAR)는 근거 · 요청서용 |  |
| 493 | `front` | [[para/areas/concept/front/half-duplex-echo-suppression\|half-duplex-echo-suppression]] | 재생 중 마이크 송신을 멈추고 재생 끝 + 여유 뒤 재개해 스피커 되먹임을 끊는다 | 통키는 세 참여자로 대체(2026-11-16) |
| 494 | `design` | [[para/areas/concept/design/time-in-current-state\|time-in-current-state]] | 경과 시간 = 지금 상태가 시작된 뒤. 현재 상태와 `<종류> N분 경과` 를 한 칸에 두 줄로 |  |
| 495 | `cs` | [[para/areas/concept/cs/consume-on-completion\|consume-on-completion]] | 소모성 자원은 계획 때가 아니라 완료 때 차감. 사용은 done 에서 계산해 취소 · 노쇼 · undo 가 자연히 되돌린다 |  |
| 496 | `back` | [[para/areas/concept/back/demo-stand-in-for-integration\|demo-stand-in-for-integration]] | 없는 외부 연동은 입구만 데모 버튼으로, 상태 전이 · 저장은 실제와 같게. 외부 결과는 그 순간 스냅샷 |  |
| 497 | `ai` | [[para/areas/concept/ai/ontology\|ontology]] | 영역의 대상·개념·속성·관계·제약을 명시한 의미 모델. 상태 변화·판단 규칙·실행 절차를 이으면 운영 결정을 돕는다 |  |
| 498 | `db` | [[para/areas/concept/db/data-lineage\|data-lineage]] | 데이터가 어느 원천에서 어떤 이동·변환을 거쳐 결과에 쓰였는지의 계보. 역추적·영향 범위의 근거 |  |
| 499 | `cs` | [[para/areas/concept/cs/pdf-text-layer\|pdf-text-layer]] | 화면 글자는 텍스트 층 · 래스터 · 윤곽선 중 하나. 쪽별 폰트 · BT/Tj · 이미지(Form 재귀 · 인라인)를 세어 가른다 |  |
| 500 | `back` | [[para/areas/concept/back/failure-reason-classification\|failure-reason-classification]] | 사유는 판정이 본 만큼만 정확하다. 얕은 판정 · 예외를 False 로 삼킴 · 저장에서 상태 뭉갬 · 판정보다 넓은 문구 |  |
| 501 | `front` | [[para/areas/concept/front/uv-atlas-overlay\|uv-atlas-overlay]] | 같은 UV 아틀라스의 검출 이미지를 셰이더로 겹쳐 3D 위 필터를 만든다. flipY · 색 공간 · 얇은 선은 팽창 후 max 축소 · hit.uv 로 부위 CSS 크롭 |  |
| 502 | `front` | [[para/areas/concept/front/broadcast-channel-snapshot-sync\|broadcast-channel-snapshot-sync]] | 한쪽이 전체 스냅샷+seq 를 쏘고 다른 쪽은 받기만. sessionId 예외 · 연결 판정 최악 = 문턱 + tick |  |
| 503 | `back` | [[para/areas/concept/back/external-write-queue\|external-write-queue]] | 내 상태 먼저 · 원천 쓰기는 op 대기열로. 2xx ≠ 반영 — 다시 읽어 확인 · 재전송 · 3회 실패 · 뒤 op 이 덮으면 앞은 확인 · 자동 쓰기는 그 사실을 아는 조작 안에 · 보내기 직전 다시 읽기 · 동기화가 다시 계산하는 재료까지 옮기기 |  |
| 504 | `back` | [[para/areas/concept/back/apns-direct-push\|apns-direct-push]] | FCM 없이 .p8 ES256 JWT(40분)로 APNs HTTP/2 직접. 카테고리 액션은 네이티브가 키체인 토큰으로 · 죽은 토큰 400 · 410 은 행 삭제 |  |
| 505 | `back` | [[para/areas/concept/back/password-login-hardening\|password-login-hardening]] | bcrypt 해시 · 없는 아이디도 가짜 해시로 같은 401 · 같은 시간 · 연속 실패 잠금 · 로그인 전 계정 목록 표면 제거 |  |
| 506 | `front` | [[para/areas/concept/front/proportional-ui-scale\|proportional-ui-scale]] | 고정 px 대신 짧은 변 배율 하나를 글자(textScaler) · 높이 · 최소 폭에. 판의 절반은 cqh 같은 비율 단위로 |  |
| 507 | `cs` | [[para/areas/concept/cs/strangler-fig\|strangler-fig]] | 원천을 감싸 쓰다 화면 하나씩 교체. 행 = 우리 id + 원천 id · 원천 필드는 덮어쓰고 우리 사실은 이벤트로 쌓기만 |  |
| 508 | `front` | [[para/areas/concept/front/surface-anchor-leader-line\|surface-anchor-leader-line]] | 메시 위 점을 매 프레임 투영해 DOM 카드와 선으로. 카메라 행렬 먼저 갱신 · raycast 가림 · visible 은 목표값 |  |
| 509 | `cs` | [[para/areas/concept/cs/labeled-upward-fallback\|labeled-upward-fallback]] | 계층 데이터 빈 칸을 상위 값으로 채우되 출처 노드를 같이 돌려 「◯◯ 전체 기준」 표기. 숨기기·조용한 대체 둘 다 아님 |  |
| 510 | `back` | [[para/areas/concept/back/empirical-limit-probing\|empirical-limit-probing]] | 외부 한도는 문서값 대신 실측 — 크기를 키우며 이분 탐색, 변형(언어)별 통과치 × 0.9 표 한 곳 · 넘으면 줄이는 순서 |  |
| 511 | `ai` | [[para/areas/concept/ai/translation-glossary-normalization\|translation-glossary-normalization]] | 번역 사전 = term × 언어별 현지명 · 별칭 · 출처 · 검수. 원문은 raw 로 · 매핑은 엔진이 내는 문자로 |  |
| 512 | `cs` | [[para/areas/concept/cs/chinese-script-conversion\|chinese-script-conversion]] | 간번 변환은 글자 · 지역 표기(s2tw · 鐳射≠雷射)까지, 현지 별명은 데이터로. 엔진 안은 간체 · 번체는 출력에서만 |  |
| 513 | `back` | [[para/areas/concept/back/deferred-stream-error\|deferred-stream-error]] | 한 연결 위 오류가 다음 요청에서 터진다. 스트림 id 로 가르기 · 제어 메시지는 공식 형식 · 오류 로그엔 채널 · 메시지 · 상태 |  |
| 514 | `front` | [[para/areas/concept/front/push-to-talk\|push-to-talk]] | 말소리 소음은 noiseSuppression · 문턱으로 안 된다. 누름 = 송신 · 뗌 = 확정, 멈춤 중 출력이 상태 판정 위 |  |
| 515 | `front` | [[para/areas/concept/front/rotated-region-layout\|rotated-region-layout]] | 마주 보는 화면은 레이아웃 한 벌 + 영역째 180°. body 포탈 오버레이는 회전을 못 받는다 |  |
| 516 | `front` | [[para/areas/concept/front/ios-input-auto-zoom\|ios-input-auto-zoom]] | iOS Safari 는 16px 미만 입력 포커스에 확대. 입력만 16px · 확대 잠금은 접근성 때문에 안 씀 |  |
| 517 | `back` | [[para/areas/concept/back/minimal-api-surface\|minimal-api-surface]] | 밖으로는 필요한 경로 · 필드만. 허용 경로 목록 고정 시험 · 일반 오류 문구 · docs 끔 · 빌드 산출물 grep |  |
| 518 | `front` | [[para/areas/concept/front/mrz-continuous-scan\|mrz-continuous-scan]] | 한 장 촬영 대신 프레임마다 MRZ 자리만 기기 안 OCR. 칸별 보정 · 검사 숫자 셋 · 연속 2 프레임 확정 · [촬영] 늘 · 실기기에서만 |  |
| 519 | `db` | [[para/areas/concept/db/pii-masking\|pii-masking]] | 원값은 저장에 보존하고 표시·전달 표면에서만 가리는 통제. 가리는 지점을 한 군데로 모은다 |  |
| 520 | `ai` | [[para/areas/concept/ai/transformer\|transformer]] | 어텐션으로 토큰 사이의 관계를 계산하는 신경망 구조 |  |
| 521 | `design` | [[para/areas/concept/design/design-system\|design-system]] | 여러 화면에서 시각적 값·컴포넌트·사용 규칙을 재사용하는 공유 기준 |  |
| 522 | `design` | [[para/areas/concept/design/design-token\|design-token]] | 색상·간격·글꼴 등 디자인 결정을 이름 붙인 값으로 관리하는 단위 |  |
| 523 | `front` | [[para/areas/concept/front/storybook\|storybook]] | UI 컴포넌트의 상태를 독립적으로 개발·문서화·검증하는 환경 |  |
| 524 | `pm` | [[para/areas/concept/pm/conversion-rate\|conversion-rate]] | 기준 집단에서 구매·가입 등 목표 행동으로 이어진 비율과 분모·기간의 해석 |  |
| 525 | `pm` | [[para/areas/concept/pm/product-planning\|product-planning]] | 고객과 사업의 목표를 문제·가설·우선순위·실행 계획으로 구체화하는 과정 |  |
| 526 | `front` | [[para/areas/concept/front/server-rendered-fragments\|server-rendered-fragments]] | 웹은 서버가 HTML 조각을 그려 갈아 끼우고(HTMX) JSON 은 앱 전용. 상태 · 권한 표시가 서버 한 곳 · 쿠키 세션이라 CSRF |  |
| 527 | `qa` | [[para/areas/concept/qa/test-tiering\|test-tiering]] | 기본 실행은 DB 없이 수 초, 실제 인프라 시험은 표식으로 전체 실행에서만. 계층 구조가 빠른 층을 만든다 |  |
| 528 | `infra` | [[para/areas/concept/infra/workload-identity\|workload-identity]] | 장기 키 대신 실행체 자신의 신원(OIDC 연합 · 관리 ID)으로 단기 토큰. 신원과 역할 배정은 다른 단계 |  |
| 529 | `infra` | [[para/areas/concept/infra/secret-store\|secret-store]] | 비밀은 레포 밖 보관소, 서버는 자기 신원으로 읽는다. 외부 시스템 주소도 비밀 · 방화벽은 열면 바로 닫기 |  |
| 530 | `back` | [[para/areas/concept/back/database-tls-verification\|database-tls-verification]] | libpq 의 sslmode=verify-full 은 asyncpg 에서 안 먹는다. ssl 인자 + 루트 CA 경로 + 기동 검사 · 실제 DB 로 1회 |  |
| 531 | `back` | [[para/areas/concept/back/pending-write-action-guard\|pending-write-action-guard]] | 외부에 보낸 쓰기가 확인 전이면 엇갈릴 다음 조작을 화면은 숨기고 서버는 거절. 빨라진 결과가 되돌리기 버튼을 앞당긴다 |  |
| 532 | `infra` | [[para/areas/concept/infra/artifact-promotion\|artifact-promotion]] | prod 에서 다시 빌드하지 않고 확인한 커밋을 fast-forward 로 올림. migration 은 따로 · 첫 배포의 정상 멈춤 · stg 관문 검사 한 번 |  |
| 533 | `infra` | [[para/areas/concept/infra/app-privacy-disclosure\|app-privacy-disclosure]] | App Store 「수집」 = 기기에서 보내 실시간보다 오래 보관. 남에게서 받은 데이터 · 미저장 스트림은 빠짐 · API 없음 |  |
| 534 | `infra` | [[para/areas/concept/infra/unlisted-app-distribution\|unlisted-app-distribution]] | 검색엔 없고 링크로만 받는 App Store 앱. 웹 신청서 · 이후 버전 모두 · 되돌릴 수 없음 · 보안은 로그인 몫 |  |
| 535 | `back` | [[para/areas/concept/back/tolerant-reader\|tolerant-reader]] | 읽는 쪽이 쓰는 칸만 꺼내고 모르는 칸 · 없는 칸 · 모르는 값에 안 깨지게. 빼기는 버티고 이름 · 모양 바꾸기는 못 버틴다 |  |
| 536 | `front` | [[para/areas/concept/front/measured-overflow-toggle\|measured-overflow-toggle]] | 펼치기 버튼을 줄바꿈 수가 아니라 scrollHeight > clientHeight 로 켠다. 서버는 숨겨 두고 그릴 때마다 잰다 |  |
| 537 | `cs` | [[para/areas/concept/cs/pilot-then-parallel-batches\|pilot-then-parallel-batches]] | 시범으로 표 · 칸을 굳히고 묶음 병렬 → 합치기 → 원천 전수 재추출. 묶음 경계가 누락 자리 · 어림 말고 세기 |  |
| 538 | `front` | [[para/areas/concept/front/system-bar-inset\|system-bar-inset]] | edge-to-edge 에서 시스템 바가 덮는 자리만큼 비운다. Flutter 목록에 padding 을 직접 주면 안전 영역이 안 더해진다 |  |
| 539 | `ai` | [[para/areas/concept/ai/consecutive-interpreter-turn-taking\|consecutive-interpreter-turn-taking]] | 통역기를 대화의 세 번째 참여자로 — 차례 끝에 말하기 · 늘 듣기 · 재생 언어 토큰 버림 + agent text · 반대 언어로 끼어들면 멈춤 |  |
| 540 | `ai` | [[para/areas/concept/ai/target-leakage\|target-leakage]] | 결과를 정한 자료(예약표 회신)가 특징 입력에 섞여 관계가 부풂 — 결과 자료는 입력에서 빼고 근거 id 로 점검 |  |
| 541 | `design` | [[para/areas/concept/design/screen-flow-map\|screen-flow-map]] | 화면을 버튼 단위 화살표로 잇고 옆에 원천 줄 단 정책 메모. 데이터(JSON)가 원본 · 캔버스는 멱등 렌더 결과 |  |
| 542 | `design` | [[para/areas/concept/design/coverage-based-region-selection\|coverage-based-region-selection]] | 대충 그린 영역이 구역 면적의 절반 이상을 덮을 때만 고르는 그림 구역 선택. 점 판정은 이웃을 주워 온다 |  |
| 543 | `design` | [[para/areas/concept/design/frequency-threshold-form-fields\|frequency-threshold-form-fields]] | 자유 글에 내용이 나오는 문서 비율로 칸(25%)과 칸 안 필수 · 선택 · 빼기(50/5%)를 정하고 나머지는 특이사항 한 칸으로 |  |
| 544 | `qa` | [[para/areas/concept/qa/input-space-enumeration\|input-space-enumeration]] | 증상마다 규칙 덧대기 전에 입력 꼴 × 데이터 조합 표를 짓고 지금 시스템에 돌려 실패 층을 센다. 완료 = 표 통과율 |  |
| 545 | `back` | [[para/areas/concept/back/graceful-degradation\|graceful-degradation]] | 선택적 하위 시스템의 모든 실패를 그 경로만 503 으로 가두고 본체 health · 계약은 그대로 뜬다. 조용한 폴백과 다르다 |  |
| 546 | `back` | [[para/areas/concept/back/external-id-mapping-table\|external-id-mapping-table]] | 외부 id 는 대응표 한 곳에만 · 내 테이블은 내 id 로만 잇기. 떼면 대응표만 지운다 · 외부 id 유일성은 실물로 확인 |  |
| 547 | `back` | [[para/areas/concept/back/paced-backfill\|paced-backfill]] | 지난 이력은 배포와 뗀 수동 작업으로. 전송 층 페이싱 · 운영 upsert 재사용(멱등) · 이어 하기 · 드라이런 대조 |  |
| 548 | `front` | [[para/areas/concept/front/client-rendered-diagram\|client-rendered-diagram]] | md 의 mermaid 는 브라우저가 그린다. 렌더러가 블록을 잡아야 하고 확인은 그려진 DOM 에서 · 색은 사이트 테마로 |  |
| 549 | `db` | [[para/areas/concept/db/usage-time-snapshot\|usage-time-snapshot]] | 나눠 쓰는 자원이 어느 사건에서 어떻게 쓰였나는 그 사건 기록의 복사값으로만 그린다. 지금 공유 상태로 다시 그리면 다른 사건이 샌다 |  |
| 550 | `infra` | [[para/areas/concept/infra/shared-service-account-quota\|shared-service-account-quota]] | 환경끼리 외부 계정을 나눠 쓰면 한도도 한 통. 로컬이 남긴 로그인이 서버 재로그인을 막는다 · 계정을 나누거나 내릴 때 해제 |  |
| 551 | `ai` | [[para/areas/concept/ai/cross-model-review\|cross-model-review]] | 쓰는 모델과 보는 모델을 나누고, 검수는 출처를 열어 줄 대조 · 이견은 원문 인용으로 가르며 검수 기준 밖(품질 · 중복 · 인쇄본)은 아무도 안 본다 |  |
| 552 | `design` | [[para/areas/concept/design/surface-state-matrix\|surface-state-matrix]] | 한 대상이 여러 화면에 나오면 표면 × 상태 표 한 장에 실제 데이터로 나란히. 말 · 한 표면만으로 오가면 결정이 뒤집힌다 · 다른 점 = 표시 하나 |  |
| 553 | `design` | [[para/areas/concept/design/zoomable-canvas-editor\|zoomable-canvas-editor]] | 크기가 데이터로 자라는 도면 편집은 화면 맞춤 대신 줌 · 팬 캔버스. 커서 기준 줌 · 빈 곳 끌기 팬 · 배율 단계 글자 · 읽기 판은 줌 없음 |  |
| 554 | `back` | [[para/areas/concept/back/changed-fields-only-write\|changed-fields-only-write]] | 칸을 전부 보내는 수정 폼은 원값끼리 먼저 비교해 바뀐 칸만 쓴다. 안 바뀐 값은 정규화 · 검사 안 함 · select 는 지금 값 지킴 · 시험 입력은 화면 폼 그대로 |  |
| 555 | `infra` | [[para/areas/concept/infra/client-server-release-pairing\|client-server-release-pairing]] | 앱 판은 붙을 서버 판과 짝으로 낸다. 서버 먼저 · 앱 나중 · iOS 는 수동 출시로 묶고 Android 는 통과 즉시 나감 · 남의 앱 변경이 섞이면 다음 prod sha 로 |  |
| 556 | `ai` | [[para/areas/concept/ai/singing-voice-synthesis-pipeline\|singing-voice-synthesis-pipeline]] | 악보 → 음소 → 길이 → 음정 → variance → acoustic → 보코더의 모델 사슬. 이음매(프레임 누적 반올림 · 반음/Hz · 모델별 토큰표)가 구현의 대부분 · 정본은 get_inputs() 실측 |  |
| 557 | `ai` | [[para/areas/concept/ai/korean-sound-change-dictionary-gap\|korean-sound-change-dictionary-gap]] | 음운 변동 뒤 음절 사전 조회는 변동 결과(읻 · 몯)가 2,350 음절 사전 밖으로 떨어져 무음이 된다 · 사전 밖 0 을 시험 조건으로 · 실패 처리는 정책으로 |  |
| 558 | `infra` | [[para/areas/concept/infra/rerunnable-refactor-script\|rerunnable-refactor-script]] | 큰 파일 리팩토링은 옮긴 결과가 아니라 옮기는 스크립트가 산출물. 줄 번호 말고 표지로 잡고 모르면 멈춘다 · rebase = 최신 원본에 다시 돌리기 |  |
| 559 | `qa` | [[para/areas/concept/qa/byte-equal-refactor-gate\|byte-equal-refactor-gate]] | 구조만 바꾸는 리팩토링은 다시 묶은 결과가 원본과 글자까지 같음으로 증명한다. 다른 자리는 미리 적은 차이 목록에만 허용 |  |
| 560 | `front` | [[para/areas/concept/front/bundle-evaluation-order\|bundle-evaluation-order]] | 번들의 모듈 순서는 import 그래프가 정한다. 직접 import 한 줄이 리스너 등록 순서를 조용히 바꾼다 · 이름 모음 하나로 고정 |  |
| 561 | `infra` | [[para/areas/concept/infra/generated-artifact-fingerprint\|generated-artifact-fingerprint]] | 커밋하는 생성물에는 소스 지문과 몸 지문 둘 다. git 은 옛 파일 수정을 생성물에 충돌 없이 섞는다 |  |
| 562 | `front` | [[para/areas/concept/front/immutable-asset-cache\|immutable-asset-cache]] | 정적 파일 주소에 내용 해시 · 그 주소만 immutable 1년 · 없으면 no-cache · 압축은 한 번. 재배포 뒤 재전송 0 |  |
| 563 | `front` | [[para/areas/concept/front/flex-scroll-chain\|flex-scroll-chain]] | 세로 flex 판 안쪽 목록이 스크롤하려면 사이 모든 상자에 flex 1 · min-height 0. 남의 조각을 끼우려고 둔 감싸개가 사슬을 잘 끊는다 |  |

---

## 4. 미결

- **`personal/` 이 갖는 문서의 종류** — SoT 가 DB 라 시드 데이터 이후에 정한다.
- **이력서 · 포트폴리오가 `personal/` 에 오나** — 발행물의 자리를 아직 안 정했다.
- **갈래를 폴더로 내릴 기준** — 한 갈래가 얼마나 두꺼워지면 하위 영역으로 가를지 안 정했다.
- **`design` 이 계속 비어 있으면** — 지울지 둘지.
