---
name: ux-report
description: >-
  Write a UX Review Dossier (UXD, UX 통합 리뷰서), or only split UX review
  results into role handoffs — two modes. Dossier: one file combining
  ux-evidence-nngroup (evidence summary, meeting brief) and ux-audit (quick
  gate, full audit) results with a verdict and role handoff — use for UXD,
  "도스리에", 통합 리뷰서, ux dossier template, 출시 전 UX 점검 기록.
  Handoff only (no dossier): split heuristic evaluation or UX review results
  into handoff messages for frontend dev, QA tester, and product/planning
  roles — use after evaluation, "팀에 넘겨줘", "handoff", 개발·QA·기획 전달.
  Legacy invocation: “ux-review-dossier”, “ux-review-dossier 해줘”,
  “handoff-pack”, “handoff-pack 해줘”, “ux-handoff”, “ux-handoff 해줘”.
---

# UX 통합 리뷰서 (UXD) · 역할별 전달

## 모드 고르기

| 요청 | 모드 |
|------|------|
| 출시·릴리즈 전 UX 점검 기록, 여러 UX 결과를 한 권으로, "통합 리뷰서", "UXD" | **통합 리뷰서(UXD)** — 아래 작성 절차 |
| "팀에 넘겨줘", "handoff", 평가 결과를 개발·QA·기획에 나눠 전달 | **역할별 전달만** — 리뷰서 없이 [references/handoff.md](references/handoff.md)의 출력만 |

리뷰서 §6 Handoff도 같은 규칙([references/handoff.md](references/handoff.md))으로 쓴다.

## 통합 리뷰서 (UXD)

**UX Review Dossier** — 한 화면·한 시점에 UX 근거·스캔·평가·결정·handoff를 **한 파일**에 모은 문서.

| 한글 | 영문 | 약칭 |
|------|------|------|
| UX 통합 리뷰서 | UX Review Dossier | **UXD** |

**SSOT:** [references/template.md](references/template.md) · [references/verdict-rubric.md](references/verdict-rubric.md) · [references/handoff.md](references/handoff.md) (§6)

**예시:** `docs/ux/dossiers/signup-2026-11-28.md`

### 트리거

- 출시·릴리즈 전 UX 점검 기록
- 여러 UX 스킬 결과를 **한 권**으로 묶을 때
- 지식 저장소 `ux-knowledge/reviews/`에 등록(선택)

### 선행

Product / Task / Device / User Group (없으면 Task 하나만 질문).

### 작성 절차

1. §0 메타 + 판정 ([verdict-rubric](references/verdict-rubric.md))
2. §1 요약 — 판정·심각도·액션 3개
3. §2 `ux-evidence-nngroup` 근거 요약 — NNG 2~3건 + 맥락
4. §3 `ux-audit` 빠른 게이트 — 5H 표 + 판정
5. §4 `ux-audit` 전체 평가 — 44항 체크리스트 (또는 보류 건)
6. §5 `ux-evidence-nngroup` 회의용 브리프 — 쟁점 있을 때만
7. §6 역할별 전달 — 개발·QA·기획 (이 스킬의 전달 모드와 같은 [handoff.md](references/handoff.md) 규칙)
8. §7 후속·지식 기록·재스캔

### 경로 규칙

| 위치 | 패턴 |
|------|------|
| 제품 레포 | `docs/ux/dossiers/{task-slug}-{YYYY-MM-DD}.md` |
| 지식 저장소(선택) | `ux-knowledge/reviews/{task-slug}-{YYYY-MM-DD}.md` |

### 지식 저장소 등록 (선택)

지식 저장소를 쓰는 팀은 지식 담당자에게 넘겨 `ux-knowledge/reviews/`에 등록하고, 원본은 날짜 폴더에 둔다.

## 역할별 전달만

휴리스틱 평가·리뷰 결과를 **역할별 실행 문구**로 분해한다. 평가 표 1개 → 받는 쪽 3~4종. 리뷰서는 쓰지 않는다.

**선행:** 이슈 목록 또는 `ux-audit` 출력(빠른 게이트·전체 평가).

분류 규칙·절차·출력·자동 전달·주의는 [references/handoff.md](references/handoff.md)를 따른다. 자동 전달은 선택이고, **보내기 전** 오너 확인.

## 연계 스킬

`ux-evidence-nngroup` (근거 요약 · 회의용 브리프) · `ux-audit` (빠른 게이트 · 전체 평가)
