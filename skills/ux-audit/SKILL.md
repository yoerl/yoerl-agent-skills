---
name: ux-audit
description: >-
  NN/G Jakob Nielsen 10 휴리스틱으로 UI를 점검하는 휴리스틱 분석, 모드 2개.
  빠른 게이트(Quick Scan): PR·작은 UI 변경에 휴리스틱 #1 #5 #9 #6 #2만 보고
  통과/보류/풀평가/조건부 통과 판정 (shallow UX gate, pass/hold/full-eval
  verdict, no time limit for agents) — PR UX review, quick heuristic check,
  "게이트", "빠른 UX 리뷰", merge before UX pass. 전체 평가: 출시 전·큰
  범위를 10 휴리스틱 정본 + 44항 체크리스트로 UI 전문가 휴리스틱 분석 —
  ux-audit, 닐슨 44항, NNG 10 heuristics, 사용성 점검표, m4a_ic 체크리스트,
  스크린샷·프로토타입 점검. 게이트가 보류·풀평가면 전체 평가로 이어간다.
  Legacy invocation: “heuristic-checklist-nngroup”,
  “heuristic-checklist-nngroup 해줘”, “quick-scan”, “quick-scan 해줘”,
  “ux-scan”, “ux-scan 해줘”.
---

# UX Audit — 빠른 게이트 · 전체 평가 (NN/G 10 + 44항)

NN/G 10 휴리스틱으로 화면·플로우·앱 UI를 점검한다. 모드를 먼저 고른다.

## 모드 고르기

| 상황 | 모드 |
|------|------|
| PR·작은 UI 변경, "게이트", "빠른 UX 리뷰" | **빠른 게이트** — 휴리스틱 5개, Critical·Major만 |
| 출시 전·큰 범위(화면·플로우 전체), "44항", 전문가 점검 | **전체 평가** — 10 휴리스틱 + 44항 |
| 빠른 게이트 판정이 `보류`·`풀평가` | 이어서 **전체 평가** |

**판정 층위:** 게이트의 **전체 판정**(통과/보류/풀평가/조건부 통과)은 변경 하나에 대한 결론이고, 44항의 **항목 판정**(예/부분/아니오/해당 없음/확인 못 함)은 질문 하나에 붙는 값이다 — 섞어 쓰지 않는다.

| 참고 | 용도 |
|------|------|
| [references/verdict-rubric.md](references/verdict-rubric.md) | 빠른 게이트 판정 — 판정 4종·결정 트리·심각도·5H 보류 신호 (사본 — 정본은 `ux-report`) |
| [references/nngroup-ten-heuristics.md](references/nngroup-ten-heuristics.md) | **NN/G 정본** — 정의·예시·팁·관련 글 링크 |
| [references/checklist-44.md](references/checklist-44.md) | 44항 질문 (**문구 변경 금지**) |

**NNG 검색:** `ux-evidence-nngroup`

## 선행

범위가 없으면 하나만 질문한다.

- 빠른 게이트: Product·Task·Device 중 하나
- 전체 평가: **Product / 대표 화면·플로우 / Device** 중 하나

## 빠른 게이트 (Quick Scan)

**10개 전부 아님** — 치명도 높은 **5개만** 스캔하고 **통과 / 보류 / 풀평가** 판정.  
에이전트는 **시간 강제 없음** (가능한 빨리; 범위·출력만 고정).

**후행:** 보류·풀평가 → 아래 **전체 평가**. 전달 → `ux-report` 역할별 전달. 근거 회의 → `ux-evidence-nngroup` 회의용 브리프. 통합 기록 → `ux-report` 통합 리뷰서.

**판정 기준:** [references/verdict-rubric.md](references/verdict-rubric.md) (사본 — 정본은 `ux-report`의 같은 이름 파일). 이 스킬만 설치해도 이 파일로 판정한다.

### 스캔 순서 (고정)

| # | 휴리스틱 | 본다 |
|---|----------|------|
| 1 | 상태·피드백 | 로딩, 저장/제출 결과, 비동기 상태 |
| 5 | 오류 방지 | 위험 행동 확인, 실수 유발 UI |
| 9 | 오류·복구 | 메시지 plain language, 해결책 |
| 6 | 인식·정보 | 숨은 필수 정보, 네비 discoverability |
| 2 | 용어 | 내부 jargon, 사용자 모르는 라벨 |

**하지 않음:** #3~#4·#7~#8·#10 전체 (보류 시 풀평가로).

### 절차

1. 범위 1줄 (Product / Task / Device).
2. 입력 검토: diff, 스크린샷, URL, 설명.
3. 위 5휴리스틱만 — **Critical / Major** 만 기록 (Minor 생략 가능).
4. 판정:

| 판정 | 조건 |
|------|------|
| **통과** | Critical 0, Major 0~1 경미 |
| **보류** | Critical≥1 또는 Major≥2 |
| **풀평가** | 영향·논쟁 큼, 범위 불명확 |
| **조건부 통과** | Critical·Major 정리됨, needs-test만 남음 |

세부(결정 트리·심각도 정의·5H 보류 신호)는 [verdict-rubric.md](references/verdict-rubric.md)를 따른다.

### 출력 (짧게)

```markdown
## Quick Scan — {Product} / {Task} / {Device}

**판정:** 통과 | 보류 | 풀평가 | 조건부 통과

| 휴리스틱 | 이슈 | 심각도 |
|----------|------|--------|

**한 줄:** …
**다음:** …
```

### 주의

- 감 코멘트 금지 — **#번호 + 심각도**.
- 위반 ≠ 반드시 수정 (1줄 트레이드오프).
- 브라우저 검증 필요하면 명시; 없으면 텍스트·스크린 기준.

## 전체 평가 (NN/G 10 + 44항)

**휴리스틱 분석(전문가 검토):** [NN/G 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) 정본 정의·팁과 **44개 세부 질문**으로 화면·플로우·앱 UI를 점검한다.  
**사용자 테스트 대체 불가** — 확인 못 한 항목은 `확인 못 함`으로 남긴다.

### 절차

1. 범위의 화면을 탐색한다. 스크린샷·URL·컴포넌트명을 메모한다.
2. 평가할 휴리스틱(#)마다 `references/nngroup-ten-heuristics.md`에서 **정의·팁**을 확인한다.
3. `references/checklist-44.md`의 **1.1 → 10.4** 순으로 각 질문에 판정을 붙인다.
4. 판정이 `아니오` 또는 `부분`이면 근거(화면 위치·요소) + 관련 NNG 원칙 한 줄 + 짧은 개선안.
5. 휴리스틱(#)별 미충족 수 집계 → 상위 5개 우선 (과업 막힘 > 반복 부담 > 다듬기).

### 판정 기준 (항목 판정)

| 판정 | 의미 |
|------|------|
| 예 | 근거와 함께 충족 |
| 부분 | 일부 화면·상태만 충족 또는 약한 충족 |
| 아니오 | 명확히 미충족 |
| 해당 없음 | 범위 밖 (예: 검색 없는 화면의 5.3) |
| 확인 못 함 | 자료·접근으로 검증 불가 |

**9.3 (사운드):** 웹·무음 환경이면 `해당 없음` + 비고. 모바일·네이티브는 확인.

### 출력 형식

```markdown
## 휴리스틱 체크리스트 — {Product} / {범위} / {Device}

### 요약
- 예: n/44 | 부분: n | 아니오: n | 해당 없음: n | 확인 못 함: n
- 미충족 상위: 1.3, 4.1, …

### 체크리스트

| ID | 판정 | 근거·비고 (NNG #) |
|----|------|-------------------|
| 1.1 | 예 | … |
| … | … | … |

### 휴리스틱별 미충족
| # | NN/G 이름 | 아니오+부분 |
|---|-----------|-------------|
| 1 | Visibility of System Status | … |

### 우선 개선 (최대 5)
1. **{ID}** — NNG #n … — 권장: …

### 다음
[ ] ux-report 역할별 전달 / [ ] 사용성 테스트
```

## 연계

| 스킬 | 용도 |
|------|------|
| `ux-evidence-nngroup` | 최신 NNG 아티클·근거 검색, 쟁점이 있으면 회의용 브리프 |
| `ux-report` | 역할별 전달(개발·QA·기획), UXD 통합 기록 |
