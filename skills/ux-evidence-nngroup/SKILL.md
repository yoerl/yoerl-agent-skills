---
name: ux-evidence-nngroup
description: >-
  Search and summarize Nielsen Norman Group (nngroup.com) as UX evidence, in
  two modes. Evidence summary (default): site search, article fetch, UX
  evidence with context check — use for NNG, Nielsen Norman, design rationale,
  usability articles, "nngroup에서 찾아줘", UX 근거. Meeting brief: one-page UX
  evidence brief for stakeholder meetings (issue, options, NNG pros/cons links,
  product context, recommendation) — use when the user names an issue,
  compares options or needs to persuade: design debate, "왜 이렇게", UX 설득,
  review meeting, heuristic tradeoff justification, "회의용 근거 1페이지".
  Legacy invocation: “nngroup”, “nngroup에서 찾아줘”, “evidence-brief”,
  “evidence-brief 해줘”, “ux-brief”, “ux-brief 해줘”.
---

# Nielsen Norman Group — 근거 요약 · 회의용 브리프

NNG 아티클·가이드를 **검색·읽기·요약**한다. 감이 아닌 **근거(제목+URL)** 를 남긴다.

## 모드 고르기

| 요청 | 모드 |
|------|------|
| 근거·아티클 찾기, NNG 요약, 휴리스틱·패턴·방법론 질문 | **근거 요약** (기본) |
| 쟁점을 말함, 옵션 비교(A vs B), 설득·회의·리뷰 ("왜 이렇게", "UX 설득") | **회의용 1페이지 브리프** |

**검색 절차 SSOT:** [references/search.md](references/search.md) — 두 모드가 같이 쓴다.  
**연계:** 평가 `ux-audit` · 통합 기록 `ux-report`

## 근거 요약

### 트리거

- 설계·리서치 **근거** 필요
- `nngroup.com` 검색·요약
- 휴리스틱·패턴·방법론 질문

### 절차

1. 질문 → **영문 키워드** (`references/search.md` 주제표).
2. `WebSearch` → `site:nngroup.com <키워드>`.
3. 관련 1~2건 `WebFetch` 본문 읽기.
4. 요약에 포함:
   - NNG 원칙 (제목+링크)
   - **우리 제품·사용자 맥락** 1문장
   - 필요 시 자사 테스트·로그 검증 제안
5. 무료 아티클·영상 우선; 유료 리포트는 언급만.

### 출력

```markdown
### NNG 근거
- **[제목](URL)** — bullet 2~4
- **우리 맥락**: …
- **관련 검색**: …
```

### 주의

- 한국어 질문 → 영문 검색 → 한국어 요약.
- NNG는 보편 원칙; 도메인은 별도 검증.

## 회의용 1페이지 브리프

회의·리뷰에서 **"NNG 링크만"이 아니라 결정 가능한 1페이지**를 만든다.

**선행:** 쟁점 1문장 (예: "모바일 햄버거 메뉴 유지 vs 전면 노출").  
**도구:** 이 스킬의 검색 방법 [references/search.md](references/search.md)(`site:nngroup.com` 검색·fetch)으로 찾는다.

### 절차

1. **쟁점** — 우리가 결정해야 할 1문장.
2. **옵션 A / B** (또는 현재안 vs 대안) 명시.
3. NNG 검색(위 도구) — 각 옵션·쟁점에 맞는 NNG 2~3건 (찬성·반대 모두).
4. **우리 맥락** — 도메인, 사용자, 화면 제약, 로그/테스트 있으면 인용.
5. **권고** — 1개 + 조건 ("~하면 A, 아니면 B").
6. **needs-test** — 데이터 없으면 다음 검증 1줄.

### 출력 (1페이지)

[references/brief-template.md](references/brief-template.md) 양식을 쓴다 — 결정 필요·권고(조건), 쟁점, NNG 근거 표, 우리 맥락, 트레이드오프 표, 다음 단계.

### 주의

- NNG는 보편 원칙; **예외 정당화는 사용자 연구**.
- 링크 던지기만 하지 말고 **표로 비교**.
- 휴리스틱 번호 태그 (#6 등) 사용.
