---
type: reference
id: 2026-11-30-fetch-http-client
title: '[API 설계 기본] fetch 로 프론트 HTTP 클라이언트 만들기'
summary: 개발을 모르는 바이브 코더가 fetch 한 줄에서 출발해 주소·에러·토큰·타임아웃을 한곳에서 처리하는 HTTP 클라이언트까지 단계별로 쌓아 가는 교육 자료
author: 이건학
date: 2026.11.30
tags:
  - 교육자료
  - 프론트엔드
  - API설계
stack:
  - JavaScript
  - fetch
links: []
---

# fetch 로 프론트 HTTP 클라이언트 만들기

> 대상: 코드를 직접 짜 본 적은 없지만 AI 로 화면을 만들고 있는 사람(바이브 코더)
> 목표: AI 가 만든 코드에 `fetch(...)` 가 여기저기 흩어져 있을 때, **그걸 왜 한곳으로
> 모아야 하는지 이해하고, AI 에게 그렇게 시킬 수 있게 되는 것**

---

## 0. 먼저 그림 하나

화면(프론트)은 데이터를 갖고 있지 않습니다. 회원 목록, 주문 내역, 게시글은 전부
**서버**에 있습니다. 화면은 필요할 때마다 서버에 **물어봐서** 받아 옵니다.

식당으로 비유하면 이렇습니다.

| 식당 | 웹 |
| --- | --- |
| 손님 | 화면(프론트) |
| 주방 | 서버(백엔드) |
| 주문서 | **요청**(request) |
| 나온 음식 | **응답**(response) |
| 주문서를 들고 오가는 직원 | **HTTP 클라이언트** ← 오늘 만들 것 |

```mermaid
sequenceDiagram
    participant 화면 as 화면(손님)
    participant 직원 as HTTP 클라이언트(직원)
    participant 서버 as 서버(주방)
    화면->>직원: 회원 목록 주세요
    직원->>서버: 요청 — GET /users
    서버-->>직원: 응답 — 200 + 회원 목록 JSON
    직원-->>화면: 회원 목록
```

손님이 주방에 직접 들어가지 않듯, 화면도 서버 안을 모릅니다. 주문서를 정해진
양식대로 써서 보내고, 돌아온 접시를 받을 뿐입니다. 이 문서는 **그 직원을 한 명
제대로 뽑아 두는 법**입니다. 직원 없이 손님마다 각자 주방에 뛰어가면 어떻게 되는지가
1~2단계, 직원을 한 명 두면 무엇이 편해지는지가 3단계부터입니다.

---

## 1. 주문서에 뭐가 적히나 — HTTP 한 장 요약

요청에는 네 가지가 적힙니다.

| 칸 | 뜻 | 예 |
| --- | --- | --- |
| 메서드 | 무엇을 하려는지 | `GET` 가져와 · `POST` 새로 만들어 · `PATCH` 일부 고쳐 · `PUT` 통째로 바꿔 · `DELETE` 지워 |
| 주소(URL) | 무엇에 대해 | `https://api.example.com/users/3` |
| 헤더 | 봉투에 붙는 메모 | `Content-Type: application/json`(본문은 JSON 이에요), `Authorization: Bearer ...`(저 로그인했어요) |
| 본문(body) | 보낼 내용 | `{"name": "건학"}` — GET 에는 보통 없음 |

```mermaid
flowchart LR
    subgraph REQ["요청 — 주문서"]
        direction TB
        M["메서드<br/>POST"] --- U["주소<br/>/users"] --- H["헤더<br/>Content-Type · Authorization"] --- B["본문<br/>{ name: 건학 }"]
    end
    subgraph RES["응답 — 나온 음식"]
        direction TB
        S["상태 코드<br/>201"] --- D["본문<br/>{ id: 3, name: 건학 }"]
    end
    REQ -- 보낸다 --> SV(("서버")) -- 돌려준다 --> RES
```

응답에는 두 가지가 핵심입니다.

| 칸 | 뜻 |
| --- | --- |
| 상태 코드 | 결과를 숫자 하나로. 앞자리만 보면 된다 |
| 본문 | 받은 데이터. 요즘은 거의 JSON |

상태 코드 앞자리 읽는 법:

| 앞자리 | 뜻 | 자주 보는 것 |
| --- | --- | --- |
| **2xx** | 성공 | `200` 됐음 · `201` 만들었음 · `204` 됐는데 돌려줄 내용 없음 |
| **4xx** | **보낸 쪽(화면) 잘못** | `400` 양식 틀림 · `401` 로그인 안 됨 · `403` 권한 없음 · `404` 없음 · `409` 충돌(이미 있음) · `422` 값 검증 실패 |
| **5xx** | **받은 쪽(서버) 잘못** | `500` 서버 오류 · `502`/`503`/`504` 서버가 아프거나 너무 느림 |

> 💡 4xx 면 화면을 고치고, 5xx 면 서버 담당자에게 알립니다. 에러가 났을 때 이
> 숫자 하나로 누구 문제인지 절반은 가려집니다.

---

## 2. 1단계 — fetch 한 줄

`fetch` 는 브라우저에 원래 들어 있는 「주문 보내기」 기능입니다. 설치할 것이 없습니다.

```js
const res = await fetch('https://api.example.com/users');
const users = await res.json();
console.log(users);
```

한 줄씩 보면:

1. `fetch(주소)` — 주문서를 보낸다. 메서드를 안 쓰면 `GET`.
2. `await` — 「음식 나올 때까지 기다려」. 서버는 멀리 있어서 바로 안 옵니다.
3. `res` — 응답 봉투. 상태 코드(`res.status`)와 본문이 들어 있습니다.
4. `res.json()` — 봉투를 열어 JSON 본문을 꺼낸다. **이것도 시간이 걸려서 `await` 가 또 필요합니다.**

여기까지가 AI 가 처음 만들어 주는 코드의 전부입니다. 잘 돌아갑니다. 서버가 늘 정상이라면요.

---

## 3. 2단계 — fetch 의 함정 두 개

### 함정 1. 404 가 나도 「성공」으로 끝난다

가장 많이 당하는 함정입니다.

```js
try {
  const res = await fetch('https://api.example.com/users/99999'); // 없는 사람
  const user = await res.json();
  console.log('성공!', user); // ← 404 인데 여기가 실행된다
} catch (e) {
  console.log('실패'); // ← 여기 안 온다
}
```

```mermaid
flowchart TD
    A["fetch 보냄"] --> B{"서버에서<br/>답이 왔나?"}
    B -- "안 옴<br/>인터넷 끊김 · 서버 꺼짐" --> C["catch 로 감 ✅ 에러로 잡힘"]
    B -- "옴" --> D{"상태 코드는?"}
    D -- "200~299" --> E["진짜 성공"]
    D -- "404 · 500 등" --> F["⚠ 그래도 성공으로 끝남<br/>catch 로 안 감"]
    style F fill:#4a1f1f,stroke:#e5534b,color:#ffd7d5
```

fetch 는 **주문서가 주방에 닿았고 뭔가 돌아왔으면** 성공으로 칩니다. 「없는 메뉴입니다」라는
쪽지가 돌아와도 배달은 성공이니까요. `catch` 로 가는 건 **인터넷이 끊겼거나 서버가
아예 안 받을 때**뿐입니다.

그래서 매번 직접 확인해야 합니다.

```js
const res = await fetch('https://api.example.com/users/99999');
if (!res.ok) {                       // ok = 상태 코드가 200~299 인가
  throw new Error(`요청 실패: ${res.status}`);
}
const user = await res.json();
```

### 함정 2. 본문이 없거나 JSON 이 아니면 `res.json()` 이 터진다

- `204 No Content`(삭제 성공 등)는 본문이 비어 있어서 `res.json()` 이 에러를 냅니다.
- 서버가 죽어서 HTML 에러 페이지를 돌려주면 그것도 JSON 이 아니라 에러가 납니다.
  이때 콘솔에 뜨는 `Unexpected token '<'` 가 바로 이것입니다. `<` 는 HTML 의 첫 글자예요.

> 💡 이 두 함정을 **모든 fetch 마다** 처리해야 합니다. 화면이 20개면 20번입니다.
> 한 군데라도 빠지면 그 화면만 에러가 안 뜨고 조용히 이상해집니다.
> 이게 3단계에서 「직원 한 명」을 두는 이유입니다.

---

## 4. 3단계 — 데이터 보내기(POST)

가져오기만 하는 GET 과 달리 보낼 때는 세 가지를 더 적습니다.

```js
const res = await fetch('https://api.example.com/users', {
  method: 'POST',                                   // ① 무엇을: 새로 만들어
  headers: { 'Content-Type': 'application/json' },  // ② 본문이 JSON 이라고 알림
  body: JSON.stringify({ name: '건학', age: 30 }),  // ③ 객체를 글자로 바꿔 담기
});
```

- `JSON.stringify` 를 빼먹으면 서버에는 `[object Object]` 라는 글자가 갑니다.
- `Content-Type` 을 빼먹으면 서버가 본문을 JSON 으로 안 읽어서 `400`/`422` 가 납니다.

자, 이제 화면마다 이런 코드가 붙어 있다고 생각해 보세요.

```text
회원목록 화면   fetch(주소) + res.ok 확인 + res.json()
회원가입 화면   fetch(주소, POST, 헤더, stringify) + res.ok 확인 + res.json()
회원수정 화면   fetch(주소, PATCH, 헤더, stringify) + res.ok 확인 + res.json()
회원삭제 화면   fetch(주소, DELETE) + res.ok 확인 + (204 라 json 하면 안 됨)
... × 화면 수
```

똑같은 걸 반복하고 있습니다. 반복은 언젠가 한 군데에서 빠집니다.

---

## 5. 4단계 — 반복을 함수 하나로 묶기

**「직원」을 뽑습니다.** 모든 요청이 이 함수 하나를 거치게 합니다.

```js
// src/api/client.js
async function request(path, { method = 'GET', body } = {}) {
  const res = await fetch(`https://api.example.com${path}`, {
    method,
    headers: body ? { 'Content-Type': 'application/json' } : {},
    body: body ? JSON.stringify(body) : undefined,
  });

  if (!res.ok) {
    throw new Error(`요청 실패: ${res.status}`);
  }
  if (res.status === 204) {
    return null; // 본문 없음
  }
  return res.json();
}
```

이제 화면에서는 이렇게만 씁니다.

```js
const users = await request('/users');
const created = await request('/users', { method: 'POST', body: { name: '건학' } });
await request('/users/3', { method: 'DELETE' });
```

그림으로 보면 이렇게 바뀝니다.

```mermaid
flowchart LR
    subgraph BEFORE["전 — 화면마다 각자 주방으로"]
        direction TB
        P1["회원목록 화면"] --> S1(("서버"))
        P2["회원가입 화면"] --> S1
        P3["회원삭제 화면"] --> S1
    end
    subgraph AFTER["후 — 직원 한 명을 거쳐서"]
        direction TB
        Q1["회원목록 화면"] --> R["request()<br/>ok 확인 · JSON · 204"]
        Q2["회원가입 화면"] --> R
        Q3["회원삭제 화면"] --> R
        R --> S2(("서버"))
    end
    BEFORE ~~~ AFTER
```

달라진 것:

| 전 | 후 |
| --- | --- |
| 화면마다 `res.ok` 확인 | `request` 안에서 한 번 |
| 화면마다 `JSON.stringify` + 헤더 | 객체를 그냥 넘기면 됨 |
| 204 처리를 화면이 기억 | `request` 가 기억 |

> 💡 **규칙은 하나입니다. 화면 코드에 `fetch` 가 직접 나오면 안 된다.**
> 이 한 줄만 AI 에게 지켜 달라고 해도 대부분의 사고가 사라집니다.

---

## 6. 5단계 — 서버 주소를 한곳에

`https://api.example.com` 이 코드에 박혀 있으면, 개발 서버 → 운영 서버로 바꿀 때
찾아다니며 고쳐야 합니다. 주소는 **환경 변수**에 둡니다.

```bash
# .env.development
VITE_API_BASE_URL=http://localhost:8000

# .env.production
VITE_API_BASE_URL=https://api.example.com
```

```js
const BASE_URL = import.meta.env.VITE_API_BASE_URL; // Vite 기준
// Next.js 면 process.env.NEXT_PUBLIC_API_BASE_URL
```

> ⚠ 프론트의 환경 변수는 **비밀이 아닙니다.** 빌드하면 화면 코드에 그대로 박혀서
> 누구나 볼 수 있습니다. 서버 주소는 괜찮지만 **API 비밀 키를 여기 두면 안 됩니다.**
> 비밀 키가 필요한 호출은 서버가 대신 해야 합니다.

---

## 7. 6단계 — 에러를 한 모양으로

지금은 실패하면 `요청 실패: 422` 라는 글자만 남습니다. 화면은 이걸로 할 수 있는 게
없습니다. 「이메일이 이미 있습니다」를 띄우려면 **서버가 보낸 에러 본문**과
**상태 코드**를 둘 다 들고 있어야 합니다.

에러 전용 상자를 하나 만듭니다.

```js
export class ApiError extends Error {
  constructor(status, data) {
    super(data?.message ?? `요청 실패 (${status})`);
    this.status = status; // 401, 404, 422 ...
    this.data = data;     // 서버가 보낸 에러 본문 그대로
  }
}
```

`request` 에서 실패 시 이걸 던집니다. 본문이 JSON 이 아닐 수도 있으니(2단계 함정 2)
조심해서 읽습니다.

```js
async function readBody(res) {
  const text = await res.text();          // 일단 글자로 받고
  if (!text) return null;                 // 비었으면 null
  try {
    return JSON.parse(text);              // JSON 이면 객체로
  } catch {
    return text;                          // 아니면 글자 그대로
  }
}
```

이제 화면은 상태 코드로 갈라서 대응할 수 있습니다.

```js
try {
  await api.users.create({ email });
} catch (e) {
  if (e instanceof ApiError && e.status === 409) {
    showMessage('이미 가입된 이메일입니다');
  } else {
    showMessage('잠시 후 다시 시도해 주세요');
  }
}
```

> 💡 **에러 본문의 모양(`message` 가 어디 있는지)은 서버와 약속해야 합니다.**
> 서버가 `{ "detail": "..." }` 로 주는데 화면이 `message` 를 찾으면 늘 빈칸입니다.
> 백엔드 담당자에게 「에러 응답 예시 하나만 보여 주세요」라고 물어보세요.

---

## 8. 7단계 — 로그인 토큰 자동으로 붙이기

로그인하면 서버가 **토큰**(출입증)을 줍니다. 이후 모든 요청에 「저 이 출입증
있어요」를 붙여야 합니다. 화면마다 붙이면 또 빠집니다. 직원이 붙이게 합니다.

```js
function getToken() {
  return localStorage.getItem('accessToken');
}

// request 안에서
const headers = {};
const token = getToken();
if (token) headers['Authorization'] = `Bearer ${token}`;
```

```mermaid
sequenceDiagram
    participant 화면
    participant C as client.js
    participant 서버
    화면->>C: 로그인(이메일, 비밀번호)
    C->>서버: POST /login
    서버-->>C: 200 + 토큰
    C-->>화면: 토큰 저장
    Note over 화면,C: 이후 모든 요청
    화면->>C: usersApi.list()
    C->>서버: GET /users<br/>Authorization: Bearer 토큰
    서버-->>C: 200 + 목록
    Note over C,서버: 토큰 만료되면
    C->>서버: GET /users
    서버-->>C: 401
    C-->>화면: /login 으로 이동
```

그리고 **401(로그인 안 됨)** 은 화면마다 처리하지 않고 여기서 한 번에 처리합니다.

```js
if (res.status === 401) {
  localStorage.removeItem('accessToken');
  window.location.href = '/login';  // 출입증 만료 → 로그인 화면으로
}
```

> ℹ 토큰을 `localStorage` 에 두는 대신 서버가 **쿠키**로 관리하는 방식도 있습니다.
> 그 경우 토큰을 직접 붙이지 않고 fetch 에 `credentials: 'include'` 를 줍니다.
> 어느 쪽인지는 **서버가 정합니다.** 화면이 마음대로 고르는 게 아닙니다.

---

## 9. 8단계 — 너무 오래 걸리면 끊기(타임아웃)

fetch 는 기본적으로 **응답이 올 때까지 무한정** 기다립니다. 서버가 멈추면 화면의
로딩 표시도 영원히 돕니다. 시간 제한을 겁니다.

```js
const res = await fetch(url, {
  signal: AbortSignal.timeout(10_000), // 10초 넘으면 포기
});
```

시간이 넘으면 `TimeoutError` 라는 이름의 에러가 납니다. 이것도 `ApiError` 로 바꿔서
화면이 한 가지 모양만 받게 합니다(아래 완성 코드 참고).

---

## 10. 9단계 — 검색 조건 붙이기(쿼리스트링)

`/users?page=2&keyword=김` 처럼 주소 뒤 `?` 에 붙는 조건을 **쿼리스트링**이라고 합니다.
손으로 이어 붙이면 한글·공백·`&` 같은 글자에서 깨집니다. 브라우저 기능에 맡깁니다.

```js
const qs = new URLSearchParams({ page: 2, keyword: '김 건학' }).toString();
// → "page=2&keyword=%EA%B9%80+%EA%B1%B4%ED%95%99"  (알아서 안전하게 바뀜)
```

값이 비어 있는(`undefined`) 조건은 빼고 붙이도록 `request` 에서 걸러 줍니다.

---

## 11. 10단계 — 주제별로 메뉴판 만들기

`request('/users/3', { method: 'PATCH', body })` 도 화면 입장에선 여전히 주소와
메서드를 알아야 합니다. 마지막으로 **주제별 메뉴판**을 만들어 화면이 주소조차 모르게
합니다.

```js
// src/api/users.js
import { request } from './client';

export const usersApi = {
  list:   (params)   => request('/users', { params }),
  get:    (id)       => request(`/users/${id}`),
  create: (data)     => request('/users', { method: 'POST', body: data }),
  update: (id, data) => request(`/users/${id}`, { method: 'PATCH', body: data }),
  remove: (id)       => request(`/users/${id}`, { method: 'DELETE' }),
};
```

화면은 이제 이렇게 읽힙니다. 개발을 몰라도 무슨 일을 하는지 보입니다.

```js
const users = await usersApi.list({ page: 1 });
await usersApi.remove(3);
```

서버 주소가 `/users` 에서 `/members` 로 바뀌면? **`users.js` 한 파일만** 고치면 됩니다.

---

## 12. 완성 — 세 층 구조

```mermaid
flowchart TD
    UI["화면 · 컴포넌트<br/><code>usersApi.list()</code><br/><i>주소 · 메서드 · fetch 를 모른다</i>"]
    API["주제별 API 파일 · users.js<br/><code>request('/users', …)</code><br/><i>주소와 메서드만 안다</i>"]
    CL["client.js<br/><code>fetch</code> + 공통 처리<br/><i>주소 조립 · 토큰 · 타임아웃 · 에러 · JSON</i>"]
    SV(("서버"))
    UI --> API --> CL --> SV
```

`request` 하나가 요청 한 번을 처리하는 순서는 이렇습니다.

```mermaid
flowchart TD
    A["request 호출"] --> B["주소 조립<br/>BASE_URL + 경로 + 쿼리스트링"]
    B --> C["헤더 붙이기<br/>토큰 · Content-Type"]
    C --> D["fetch 보냄<br/>10초 타임아웃"]
    D --> E{"답이 왔나?"}
    E -- "안 옴" --> X0["ApiError status 0<br/>연결 불가 · 시간 초과"]
    E -- "옴" --> F["본문 읽기<br/>빈 본문이면 null · JSON 아니면 글자"]
    F --> G{"401?"}
    G -- "예" --> L["토큰 지우고 /login 으로"]
    G -- "아니오" --> H{"res.ok?"}
    L --> H
    H -- "아니오" --> X1["ApiError status · 서버 에러 본문"]
    H -- "예" --> OK["데이터 돌려줌"]
    style X0 fill:#4a1f1f,stroke:#e5534b,color:#ffd7d5
    style X1 fill:#4a1f1f,stroke:#e5534b,color:#ffd7d5
    style OK fill:#1d3a26,stroke:#3fb950,color:#d2f5dc
```

```text
src/api/
├── client.js     직원 한 명 (request · ApiError)
├── users.js      회원 메뉴판
├── orders.js     주문 메뉴판
└── ...
```

### `src/api/client.js` 전체

```js
const BASE_URL = import.meta.env.VITE_API_BASE_URL;
const TIMEOUT_MS = 10_000;

export class ApiError extends Error {
  constructor(status, data, message) {
    super(message ?? data?.message ?? `요청 실패 (${status})`);
    this.name = 'ApiError';
    this.status = status; // 0 이면 서버까지 못 감(네트워크·타임아웃)
    this.data = data;
  }
}

function buildUrl(path, params) {
  const qs = new URLSearchParams();
  for (const [key, value] of Object.entries(params ?? {})) {
    if (value !== undefined && value !== null && value !== '') {
      qs.set(key, value);
    }
  }
  const query = qs.toString();
  return `${BASE_URL}${path}${query ? `?${query}` : ''}`;
}

async function readBody(res) {
  const text = await res.text();
  if (!text) return null;
  try {
    return JSON.parse(text);
  } catch {
    return text;
  }
}

export async function request(path, { method = 'GET', params, body, headers = {} } = {}) {
  const finalHeaders = { ...headers };

  const token = localStorage.getItem('accessToken');
  if (token) finalHeaders['Authorization'] = `Bearer ${token}`;

  // 파일 업로드(FormData)는 브라우저가 Content-Type 을 직접 정해야 한다
  const isForm = body instanceof FormData;
  if (body !== undefined && !isForm) {
    finalHeaders['Content-Type'] = 'application/json';
  }

  let res;
  try {
    res = await fetch(buildUrl(path, params), {
      method,
      headers: finalHeaders,
      body: body === undefined ? undefined : isForm ? body : JSON.stringify(body),
      signal: AbortSignal.timeout(TIMEOUT_MS),
    });
  } catch (e) {
    // 서버에서 답이 안 온 경우: 인터넷 끊김 · 서버 꺼짐 · 시간 초과
    const message = e.name === 'TimeoutError'
      ? '서버 응답이 너무 늦습니다'
      : '서버에 연결할 수 없습니다';
    throw new ApiError(0, null, message);
  }

  const data = await readBody(res);

  if (res.status === 401) {
    localStorage.removeItem('accessToken');
    window.location.href = '/login';
  }
  if (!res.ok) {
    throw new ApiError(res.status, data);
  }
  return data;
}
```

60줄 남짓입니다. 이 파일 하나가 1~10단계의 모든 함정을 막습니다.

---

## 13. 바이브 코딩할 때 — AI 에게 이렇게 시키기

처음부터 이렇게 말해 두면 AI 가 fetch 를 흩뿌리지 않습니다.

```text
API 호출은 다음 규칙을 지켜 줘.

1. 화면(컴포넌트) 코드에서 fetch 를 직접 쓰지 마.
2. src/api/client.js 에 request 함수 하나를 두고 모든 호출이 거기를 거치게 해.
   - 서버 주소는 환경 변수 VITE_API_BASE_URL 에서 읽어
   - res.ok 가 아니면 status 와 서버 에러 본문을 담은 ApiError 를 던져
   - 204 나 빈 본문이면 null 을 돌려줘
   - 로그인 토큰은 request 안에서 Authorization 헤더로 붙여
   - 401 이면 토큰 지우고 /login 으로 보내
   - 10초 타임아웃
3. 주제별로 src/api/users.js 처럼 파일을 나누고, 화면은 usersApi.list() 처럼 부르게 해.
4. 비밀 키는 프론트에 두지 마.
```

이미 만들어진 프로젝트라면:

```text
프로젝트 전체에서 fetch( 를 검색해서 목록을 보여 줘.
그다음 위 규칙대로 src/api/ 로 옮기고, 화면 코드에 fetch 가 하나도 안 남았는지 다시 검색해서 확인해 줘.
```

마지막 줄이 중요합니다. **「다 옮겼다」는 말 대신 검색 결과 0개를 확인**하세요.

---

## 14. 점검표

AI 가 만든 코드를 받았을 때 이것만 봅니다.

- [ ] 화면 파일에서 `fetch(` 를 검색하면 0개인가
- [ ] 서버 주소(`http...`)가 코드에 직접 적혀 있지 않은가
- [ ] 존재하지 않는 id 로 요청했을 때 화면에 에러가 뜨는가(함정 1)
- [ ] 삭제 버튼을 눌렀을 때 콘솔에 `Unexpected end of JSON` 이 안 뜨는가(함정 2)
- [ ] 서버를 끈 채 화면을 열면 로딩이 영원히 돌지 않고 안내가 뜨는가(타임아웃)
- [ ] 로그아웃 상태로 로그인 필요한 화면에 가면 로그인 화면으로 가는가(401)
- [ ] `.env` 에 비밀 키가 없는가

---

## 15. 자주 보는 증상 → 원인

| 증상 | 원인 | 몇 단계 |
| --- | --- | --- |
| 에러인데 화면은 아무 반응 없음 | `res.ok` 확인 안 함 | 2 |
| `Unexpected token '<'` | 서버가 JSON 대신 HTML(에러 페이지)을 줌. 주소가 틀렸거나 서버 오류 | 2 |
| `Unexpected end of JSON input` | 빈 본문(204)에 `res.json()` 호출 | 2 |
| 서버가 `400`/`422` | `JSON.stringify` 나 `Content-Type` 빠짐, 또는 필드 이름이 서버와 다름 | 3 |
| 로컬에선 되는데 배포하면 안 됨 | 서버 주소가 `localhost` 로 박혀 있음 | 5 |
| 에러 메시지가 늘 「요청 실패」 | 서버 에러 본문의 모양을 화면이 모름 | 6 |
| 어떤 화면만 `401` | 그 화면만 토큰을 안 붙임 | 7 |
| 로딩이 끝나지 않음 | 타임아웃 없음 | 8 |
| 콘솔에 `CORS` 빨간 글씨 | **서버 설정 문제.** 화면 코드로 못 고친다. 서버 담당자에게 화면 주소를 알려 허용해 달라고 한다 | — |

---

## 16. 용어

| 말 | 뜻 |
| --- | --- |
| API | 서버가 「이 주소로 이렇게 물어보면 이렇게 답해 줄게」라고 열어 둔 창구 목록 |
| 엔드포인트 | 그 창구 하나. `GET /users` 처럼 메서드 + 주소 한 쌍 |
| HTTP 클라이언트 | 요청을 보내고 응답을 받는 쪽 코드. 오늘 만든 `client.js` |
| JSON | `{"name": "건학"}` 처럼 생긴, 서버와 화면이 주고받는 글자 형식 |
| 토큰 | 로그인하면 받는 출입증. 요청마다 보여 준다 |
| 환경 변수 | 개발/운영마다 다른 값을 코드 밖에 두는 설정 |
| 타임아웃 | 정해 둔 시간 안에 답이 없으면 포기하는 것 |
| CORS | 브라우저가 「다른 주소의 서버에 함부로 묻지 마」라고 막는 보안 규칙. 서버가 허락해야 풀린다 |

---

## 다음에 볼 것

- 화면에서 로딩·캐시·재요청까지 맡기고 싶다면 TanStack Query(React Query) — 오늘 만든
  `usersApi` 를 그대로 그 안에서 부르면 됩니다. 이 문서의 구조가 그 밑바탕입니다.
- 같은 요청을 두 번 보내도 안전한가 → [[2026-08-10-idempotency-in-our-decisions]]
