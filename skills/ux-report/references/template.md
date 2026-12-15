# UX 통합 리뷰서 (UXD) — 템플릿

> UX Review Dossier. 약칭 **UXD**. 도스리에 = 관련 UX 자료 한 묶음.

```markdown
# UX Review Dossier — {Product} / {Task} / {Device}

| 항목 | 값 |
|------|-----|
| Product | |
| Task | |
| User Group | |
| Device | |
| 작성 | YYYY-MM-DD |
| 코드 기준 | (선택) `path/to/page` |
| 판정 | 통과 | 보류 | 풀평가 완료 | 조건부 통과 |

## 1. 요약

**판정:** …

| 심각도 | 개수 |
|--------|------|
| Critical | |
| Major | |
| Minor | |
| needs-test | |

**권고·다음 액션**
1. …
2. …
3. …

## 2. NNG 배경 (ux-evidence-nngroup 근거 요약)

| 아티클 | 이 화면과의 관련 |
|--------|------------------|
| [제목](URL) | … |

**우리 맥락:** …

## 3. Quick Scan (ux-audit 빠른 게이트)

**최초 판정:** 통과 | 보류 | 풀평가

| 휴리스틱 | 이슈 | 심각도 |
|----------|------|--------|
| #1 #5 #9 #6 #2 | … | |

## 4. Heuristic Checklist (ux-audit 전체 평가)

- 예/부분/아니오 요약: …
- 미충족 상위 ID: …

| ID | 판정 | 근거·비고 (NNG #) |
|----|------|-------------------|

**우선 개선 (최대 5):** …

## 5. 결정 기록 (ux-evidence-nngroup 회의용 브리프)

해당 없음 | 쟁점 / 옵션 A·B / 권고

## 6. Handoff (ux-report 역할별 전달)

### → 화면 개발
### → QA
### → 기획

## 7. 맥락 검증·후속

| 항목 | 내용 |
|------|------|
| 자사 테스트 | |
| 지식 저장소 | |
| 재스캔 | |
```

판정 기준: `verdict-rubric.md` · §6 분류 규칙·절차: `handoff.md`