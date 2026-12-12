# yoerl-agent-skills

회사·CulWonder 하네스와 **독립**인 에이전트 스킬 모음. 테스트 시나리오·상세 TC·시나리오 풀 문서·시맨틱 HTML·UX 리뷰·사업기획 워크플로를 [Cursor Skills](https://cursor.com/docs/agent/skills) 형식으로 제공한다.

## 설치

```sh
# 스킬별 설치
npx skills add yoerl/yoerl-agent-skills@test-scenario -y
npx skills add yoerl/yoerl-agent-skills@test-case -y
npx skills add yoerl/yoerl-agent-skills@test-scenario-full -y
npx skills add yoerl/yoerl-agent-skills@semantic-html -y
npx skills add yoerl/yoerl-agent-skills@ux-evidence-nngroup -y
npx skills add yoerl/yoerl-agent-skills@ux-scan -y
npx skills add yoerl/yoerl-agent-skills@ux-brief -y
npx skills add yoerl/yoerl-agent-skills@ux-handoff -y
npx skills add yoerl/yoerl-agent-skills@ux-report -y
npx skills add yoerl/yoerl-agent-skills@ux-audit -y
npx skills add yoerl/yoerl-agent-skills@biz-model-check -y
npx skills add yoerl/yoerl-agent-skills@biz-revenue-design -y
npx skills add yoerl/yoerl-agent-skills@biz-hypothesis-test -y
npx skills add yoerl/yoerl-agent-skills@estc-card -y
```

## 이름 규칙

UX 스킬 이름은 `ux-{하는 일}`을 따르며, 특정 출처에만 기대는 스킬은 출처를 뒤에 붙인다 (`ux-{하는 일}-{출처}`). 사업기획 스킬 이름은 `biz-{하는 일}`을 따른다. 상태 설계 카드 스킬 이름은 `estc-card`다.

| 예전 이름 | 새 이름 |
|----------|---------|
| `quick-scan` | `ux-scan` |
| `heuristic-checklist-nngroup` | `ux-audit` |
| `nngroup` | `ux-evidence-nngroup` |
| `evidence-brief` | `ux-brief` |
| `handoff-pack` | `ux-handoff` |
| `ux-review-dossier` | `ux-report` |

## 스킬 목록

| 스킬 | 설명 |
|------|------|
| **test-scenario** | `TS-*`당 파일 1개 — `TS→TC` 트리·케이스 표. 실행·판정·하위 TS 없음. 케이스마다 필수 칸 **만든 기준**(목표·위험·요구·논리·품질 5가지 기준 중 하나 이상), 필수 **관점 점검** 표, 우선순위 P1~P3 정의 |
| **test-case** | 10개 항목 고정 양식의 상세 TC. 시나리오 **케이스 표**의 `TC-*` ID와 연동. 필수 칸 **만든 기준** 포함 |
| **test-scenario-full** | **시나리오 1개 = md 파일 1개.** 그 파일에 시나리오 정보 + 케이스 요약표 + **모든 TC 상세**(목적·유형·우선순위·전제·입력·절차·기대 결과·실행 결과 칸). 필수 칸 **만든 기준**·필수 **관점 점검** 표 포함. 단독 설치 가능 |
| **semantic-html** | WHATWG HTML 카탈로그 + tiered 절차 (A/B/C 참조)로 시맨틱 마크업·리팩터링 |
| **ux-audit** | NN/G 10휴리스틱 정본 + **44항** 체크리스트 — 전문가 휴리스틱 점검
| **ux-evidence-nngroup** | nngroup.com `site:` 검색 + 아티클 fetch·요약·맥락 검증 |
| **ux-scan** | PR·작은 변경용 5휴리스틱 얕은 스캔 — 통과/보류/풀평가 (에이전트 시간 강제 없음) |
| **ux-brief** | 회의용 UX 근거 1페이지 — 쟁점, NNG 찬반, 권고 |
| **ux-handoff** | 평가 결과를 화면개발·QA·기획 handoff 문구로 분해 |
| **ux-report** | **UX 통합 리뷰서 (UXD)** — 5스킬 결과 + 판정 기준을 한 md에 통합 |
| **biz-model-check** | 비즈니스 모델 4칸(핵심제공가치·수익공식·핵심자원·핵심프로세스) 진단 — 1쪽 진단표 |
| **biz-revenue-design** | 구독·수수료·광고·제휴·무료+유료 비교, 필요한 손님 수 계산 — 비교표·요금안 |
| **biz-hypothesis-test** | 가장 위험한 가정 선정, 인터뷰 질문·작은 시험·통과 기준 — 검증 계획서 |
| **estc-card** | 업무 한 건의 ESTC(Entity·State·Transition·Constraint) 설계 카드 — 새 카드 만들기 / 기존 설계 점검 / ESTC로 만들 대상 고르기(후보 비교·순위) 3모드. 상태별 허용·금지 행동, 상태×사건 표, 항상 지킬 규칙, 미정 목록. 문서만 만들고 승인·실행은 하지 않음 |

### UX 스킬 파이프라인

```
ux-scan → (보류) → ux-audit → ux-handoff
                ↘ ux-brief (회의·논쟁 시)
ux-evidence-nngroup (어디서든 근거 검색)
        ↘ ux-report (UXD 통합 기록)
```

**UXD** = UX Review Dossier (UX 통합 리뷰서). 판정: `ux-report/references/verdict-rubric.md`

NNG·휴리스틱 정본 wiki: `knowledge/wiki/ux-knowledge/` (오너 knowledge 레포, 선택).

### 사업기획 스킬 파이프라인

```
biz-model-check (진단) → biz-revenue-design (수익 설계) → biz-hypothesis-test (검증)
```

각 스킬은 단독 설치해도 동작한다. 호출 예: "우리 사업 4칸 진단해줘", "수익모델 비교해줘", "가설 검증 계획 짜줘".

## harness_culwonder와의 관계

동일 워크플로가 [harness_culwonder](https://github.com/yoerl/harness_culwonder)에 **CulWonder 전용으로 래핑**되어 있다:

| 이 레포 (일반) | harness_culwonder (CulWonder) |
|----------------|-------------------------------|
| `test-scenario` 스킬 | `/culwonder-test-scenario <흐름>` 명령 |
| `test-case` 스킬 | `/culwonder-test-case-create-all` 명령 |
| `semantic-html` 스킬 | `skills/semantic-html/` (동일 WHATWG v2 본문) |

하네스는 CulWonder init·wiki·agent-safety 룰과 번들되어 제품 레포에 배포한다. 이 레포는 **어떤 프로젝트에도** `npx skills add`로 직접 설치할 수 있다.

## 출처·라이선스

MIT License — see [LICENSE](LICENSE).

**Attribution**

- `ux-audit`: NN/G [10 heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) + m4a_ic 44항 체크리스트
- `test-scenario` · `test-case`: harness_culwonder `skills/culwonder/references/` 시나리오·TC 워크플로에서 일반화
- `semantic-html`: harness_culwonder `skills/semantic-html/` (SKILL.md, references/*, evals)에서 복사 (MIT)