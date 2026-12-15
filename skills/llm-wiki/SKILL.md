---
name: llm-wiki
description: >-
  Build and run an LLM-maintained wiki: raw sources that are only read, wiki
  pages the agent writes, an index.md catalog, a log.md timeline, and a schema
  file with the rules. Covers three flows — ingest (read a new source, write a
  summary page, update related pages, index, log), query (find via index, answer
  with evidence, file valuable answers back), lint (contradictions, stale
  claims, orphans, missing links, empty concepts). Use when the user wants to
  start a wiki or knowledge base kept up by the agent, add a document to it,
  ask a question against it, or check its health. Not for one-off document
  summaries or plain search. Triggers: "llm wiki", "위키 만들어줘", "자료를 위키에 정리",
  "위키에 추가", "위키 점검", "지식 베이스 쌓기".
---

# llm-wiki — 에이전트가 쌓고 갱신하는 위키

## 언제 쓰나 · 시작 전 확인

- **쓰는 때:** 자료(글·논문·회의록·메모)가 계속 늘고, 질문할 때마다 처음부터 다시 읽지 않도록 **정리된 페이지로 쌓아 두고 싶을 때.**
- **안 쓰는 때:** 문서 하나를 한 번 요약하는 일, 단순 검색.
- **시작 전에 확인한다 (모르면 한 번에 묻는다):**
  1. 위키를 둘 폴더(없으면 새로 만들어도 되는지).
  2. 주제와 독자(개인 메모 / 연구 / 팀).
  3. 원본 자료가 어디 있는지, 원본에 **비밀값·개인정보**가 섞여 있는지.
  4. 하나씩 같이 보며 넣을지, 여러 개를 한꺼번에 넣을지.
- 이미 위키 폴더와 스키마 파일이 있으면 **새로 만들지 않고 그 규칙을 먼저 읽는다.**

**참고한 공개 자료:** Andrej Karpathy가 공개한 아이디어 문서 "LLM Wiki"(https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f, 확인일 2026-12-15). 자료를 질문할 때마다 다시 찾는 대신 **에이전트가 위키를 점진적으로 쌓고 갱신한다**는 개념과 원본·위키·스키마 3층, ingest·query·lint 흐름을 참고했다. 문서에 라이선스 표기가 없어 **원문을 옮기지 않고 개념만** 직접 쓴 절차다.

## 1. 구조 (3층)

```
my-wiki/
├── AGENTS.md (또는 CLAUDE.md)  ← 스키마: 규칙·흐름. 에이전트가 가장 먼저 읽는다
├── raw/                        ← 원본 자료. 읽기만 한다
├── wiki/                       ← 에이전트가 쓰는 페이지
│   ├── index.md                ← 목차(페이지마다 링크 + 한 줄 요약)
│   ├── log.md                  ← 시간순 기록(한 줄씩 덧붙임)
│   ├── sources/                ← 원본 하나당 요약 페이지
│   └── topics/                 ← 개념·인물·주제 페이지
```

- **원본(raw/)은 읽기만 한다.** 수정·덮어쓰기·이동 금지. 삭제는 사용자 승인 뒤에만.
- **위키(wiki/)는 에이전트가 쓴다.** 사람은 읽고 고치라고 지시한다.
- **스키마**에 폴더 구조·페이지 양식·흐름·금지 사항을 적어 둔다. 다음 세션의 에이전트도 같은 규칙으로 일하게 하는 파일이다. 예시는 `references/schema-example.md`.
- 폴더 이름은 예시다. 사용자가 이미 쓰는 구조가 있으면 그대로 따른다.

## 2. 만들기 (처음 한 번)

1. 위 확인 4가지를 받는다.
2. 폴더와 `index.md`·`log.md`·스키마 파일을 만든다(`references/schema-example.md`를 바탕으로 주제에 맞게 고친다).
3. 만든 구조를 사용자에게 보여 주고 스키마 규칙을 확인받는다. 이후 규칙을 바꾸면 스키마 파일에 반영한다.

## 3. ingest — 새 자료 넣기

1. 원본을 `raw/`에 둔다(사용자가 이미 둔 것을 쓴다). 원본은 수정하지 않는다.
2. 읽고 **핵심 3~5가지를 사용자에게 먼저 말한다.** 강조할 점이 있는지 묻는다(하나씩 넣는 모드일 때).
3. `wiki/sources/`에 **요약 페이지**를 쓴다: 원본 위치, 핵심 주장, 근거, 확인 상태(`[확인]/[추정]/[모름]`). 양식은 `references/page-format.md`.
4. 관련 `topics/` 페이지를 **갱신**한다: 새 내용 추가, 기존 주장과 **어긋나면 지우지 말고 두 주장과 출처를 나란히 적고 표시**한다.
5. 새 페이지가 있으면 `index.md`에 링크와 한 줄 요약을 넣는다.
6. `log.md`에 한 줄을 덧붙인다: `날짜 · ingest · 원본 · 만들거나 고친 페이지`.
7. 끝에 보고한다: 만든 페이지, 고친 페이지, 모순 후보, **원본에 없어서 못 채운 곳**.

한 자료가 여러 페이지에 영향을 준다. 고친 페이지를 빠뜨리지 않도록 목록을 만들어 두고 하나씩 처리한다.

## 4. query — 위키에 묻기

1. **`index.md`를 먼저 읽고** 관련 페이지를 고른다. 페이지가 많아지면 전부 읽지 말고 index로 좁힌 뒤 필요한 페이지만 연다.
2. 고른 페이지를 읽고 답한다. **답마다 근거 페이지(필요하면 원본)를 표시**하고 `[확인]/[추정]/[모름]`을 구분한다.
3. 위키에 답이 없으면 **없다고 말한다.** 지어내지 않는다. 원본을 추가로 찾아볼지 묻는다.
4. 여러 페이지를 엮은 **가치 있는 답**(비교·정리·새 관점)은 "위키에 저장할까요?"라고 묻고, 승인되면 새 페이지로 쓴 뒤 index·log를 갱신한다. 묻지 않고 저장하지 않는다.

## 5. lint — 위키 점검

주기적으로 또는 사용자가 요청할 때 한다. 항목은 `references/lint-checklist.md`. 요약:

- 서로 어긋나는 주장, 새 자료로 낡은 주장
- 어디서도 링크되지 않은 **고아 페이지**, 있어야 할 상호 링크
- 여러 곳에서 언급되지만 **페이지가 없는 개념**, 내용이 빈 페이지
- index에 없는 페이지, 링크가 깨진 곳, 근거 표시가 없는 주장

**점검 결과는 목록으로 보고하고, 고치는 것은 사용자 승인 뒤에 한다.** 페이지 삭제·병합은 특히 승인 뒤에만 한다. 점검한 날짜와 결과를 `log.md`에 한 줄 남긴다.

## 6. 지켜야 할 것

- **원본은 읽기만.** 덮어쓰기 금지, 삭제는 승인 뒤.
- **비밀값(키·토큰·비밀번호)과 개인정보는 위키에 쓰지 않는다.** 원본에 있으면 해당 부분은 옮기지 않고 "민감 정보 있음"만 적고 알린다.
- **근거 표시:** 모든 주장에 원본 파일/링크를 단다. 근거 없는 내용은 `[추정]`이나 `[모름]`으로 쓴다.
- 모순을 **조용히 덮어쓰지 않는다.** 양쪽을 남기고 표시한다.
- 승인 없이 위키 밖 파일을 고치지 않는다. 외부로 게시·전송하지 않는다.
- 큰 위키는 index로 먼저 좁혀 읽는다. 한 번에 전부 읽지 않는다.
- 보고는 짧게: 한 일, 고친 페이지, 못 한 것, 사용자가 정할 것.

## references

- `references/schema-example.md` — 스키마 파일 예시(복사해 고쳐 쓴다)
- `references/page-format.md` — 요약 페이지·주제 페이지·index·log 양식
- `references/lint-checklist.md` — 점검 체크리스트와 보고 양식
