# yoerl-agent-skills

회사·CulWonder 하네스와 **독립**인 에이전트 스킬 모음. 테스트 시나리오·상세 TC·시나리오 풀 문서·시맨틱 HTML·UX 리뷰·사업기획 워크플로를 [Cursor Skills](https://cursor.com/docs/agent/skills) 형식으로 제공한다.

## 설치

```sh
# 스킬별 설치
npx skills add yoerl/yoerl-agent-skills@test-scenario -y
npx skills add yoerl/yoerl-agent-skills@test-case -y
npx skills add yoerl/yoerl-agent-skills@test-scenario-full -y
npx skills add yoerl/yoerl-agent-skills@test-design -y
npx skills add yoerl/yoerl-agent-skills@test-run -y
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
npx skills add yoerl/yoerl-agent-skills@estc-modeling -y
npx skills add yoerl/yoerl-agent-skills@cloudtype-cli -y
npx skills add yoerl/yoerl-agent-skills@eval-harness -y
npx skills add yoerl/yoerl-agent-skills@prompt-eval -y
npx skills add yoerl/yoerl-agent-skills@skill-eval -y
npx skills add yoerl/yoerl-agent-skills@llm-wiki -y
# 외부 스킬(다른 저장소, 설치 후 실행 전 내용 확인 — 아래 '외부 스킬' 절 참고)
npx add-skill Astro-Han/karpathy-llm-wiki
# 외부 스킬(공식 공개 저장소, 목록만 보기 — 설치는 스킬을 골라서)
npx skills add anthropics/skills --list
```

## 이름 규칙

UX 스킬 이름은 `ux-{하는 일}`을 따르며, 특정 출처에만 기대는 스킬은 출처를 뒤에 붙인다 (`ux-{하는 일}-{출처}`). 사업기획 스킬 이름은 `biz-{하는 일}`을 따른다. 테스트 스킬 이름은 `test-{하는 일}`을 따른다 (`test-scenario`·`test-case`·`test-scenario-full`·`test-design`·`test-run`). ESTC 스킬 이름은 `estc-{하는 일}`을 따른다 (`estc-card`·`estc-modeling`). 특정 도구의 CLI 사용 스킬은 `{도구}-cli`를 따른다 (`cloudtype-cli`). 평가 도구·방법 스킬은 대상 이름을 그대로 쓴다 (`eval-harness`·`prompt-eval`·`skill-eval`). 지식 정리 스킬은 하는 일을 그대로 쓴다 (`llm-wiki`).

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
| **test-scenario** | `TS-*`당 파일 1개 — `TS→TC` 트리·케이스 표. 실행·판정·하위 TS 없음. 양식 스킬(작성 규칙 정본: `test-design`). 케이스마다 필수 칸 **테스트 케이스 생성 기준**(목표·위험·요구·논리·품질 5가지 기준 중 하나 이상)과 **테스트 난이도**(쉬움·보통·어려움), 만들기 전 **생성 범위 질문**(목표는 기본), **관점 점검** 표(해당하는 칸만), 우선순위 P1~P3 정의 |
| **test-case** | 10개 항목 고정 양식의 상세 TC. 시나리오 **케이스 표**의 `TC-*` ID와 연동. 양식 스킬(작성 규칙 정본: `test-design`). 필수 칸 **테스트 케이스 생성 기준** 포함 |
| **test-scenario-full** | **시나리오 1개 = md 파일 1개.** 그 파일에 시나리오 정보 + 케이스 요약표 + **모든 TC 상세**(목적·유형·우선순위·전제·입력·절차·기대 결과·실행 결과 칸). 필수 칸 **테스트 케이스 생성 기준**·**관점 점검** 표(해당하는 칸만) 포함. 양식 스킬(작성 규칙 정본: `test-design`). 단독 설치 가능 |
| **test-design** | 기획 시나리오 확정 뒤 **TS·TC를 문서로 설계.** 생성 범위 먼저 묻기(목표 기본), 케이스마다 `테스트 케이스 생성 기준`·`테스트 난이도`, 확정 전 실행 담당 확인, 확정 조건. 실행·판정은 하지 않음. 단독 설치 가능 |
| **test-run** | 확정된 TC를 **실행하고 케이스별 판정을 기록.** 시작 전 한 장(폭 예외·한 브라우저 두 계정·외부 응답 대체·시작 조건), 난이도별 `테스트 실행 범위` 질문, 판정 7종·약한 쪽 우선 규칙. 집계·목표 달성은 다루지 않음. 단독 설치 가능 |
| **semantic-html** | WHATWG HTML 카탈로그 + tiered 절차 (A/B/C 참조)로 시맨틱 마크업·리팩터링 |
| **ux-audit** | NN/G 10휴리스틱 정본 + **44항** 체크리스트 — 전문가 휴리스틱 점검 |
| **ux-evidence-nngroup** | nngroup.com `site:` 검색 + 아티클 fetch·요약·맥락 검증 |
| **ux-scan** | PR·작은 변경용 5휴리스틱 얕은 스캔 — 통과/보류/풀평가 (에이전트 시간 강제 없음) |
| **ux-brief** | 회의용 UX 근거 1페이지 — 쟁점, NNG 찬반, 권고 |
| **ux-handoff** | 평가 결과를 화면개발·QA·기획 handoff 문구로 분해 |
| **ux-report** | **UX 통합 리뷰서 (UXD)** — 5스킬 결과 + 판정 기준을 한 md에 통합 |
| **biz-model-check** | 비즈니스 모델 4칸(핵심제공가치·수익공식·핵심자원·핵심프로세스) 진단 — 1쪽 진단표 |
| **biz-revenue-design** | 구독·수수료·광고·제휴·무료+유료 비교, 필요한 손님 수 계산 — 비교표·요금안 |
| **biz-hypothesis-test** | 가장 위험한 가정 선정, 인터뷰 질문·작은 시험·통과 기준 — 검증 계획서 |
| **estc-card** | 업무 한 건의 ESTC(Entity·State·Transition·Constraint) 설계 카드 — 새 카드 만들기 / 기존 설계 점검 / ESTC로 만들 대상 고르기(후보 비교·순위) 3모드. 상태별 허용·금지 행동, 상태×사건 표, 항상 지킬 규칙, 미정 목록. 문서만 만들고 승인·실행은 하지 않음 |
| **estc-modeling** | 업무 하나를 **대상 → 상태 → 전이 → 제약** 순서로 정리해 ESTC 업무 카드 초안을 쓰는 절차. 항목마다 `[확인]/[추정]/[모름]`, 가드와 제약 구분, 열린 질문에만 사용자 결정 거리. 문서만 만들고 승인·실행은 하지 않음. 단독 설치 가능 |
| **eval-harness** | EleutherAI lm-evaluation-harness로 공개 벤치마크를 돌리는 안내 — 백엔드 설치, 과제 고르기, 로컬·API 모델 실행, 샘플 저장, 결과 읽기와 과대 해석 주의. 단독 설치 가능 |
| **prompt-eval** | promptfoo로 프롬프트·모델 출력을 점검하는 안내 — 설정 파일, A/B 비교, JSON 검증, LLM 판정자 주의, CI 품질 기준. 단독 설치 가능 |
| **skill-eval** | 스킬 평가 설계·실행 절차 — evals.json, 깨끗한 서브에이전트·정답 미공개·별도 채점, 통과/실패/미확인, 원인 분리·재실행, 트리거 평가. 단독 설치 가능 |
| **llm-wiki** | 에이전트가 쌓고 갱신하는 위키 — 원본(읽기만)·위키 페이지·index·log·스키마 구조, ingest·query·lint 3흐름, 근거와 `[확인]/[추정]/[모름]` 표시, 비밀값·개인정보 금지. 단독 설치 가능 |
| **cloudtype-cli** | Cloudtype CLI(`ctype`) 설치·로그인·배포(`apply`)·로그·터미널 접속 사용법과 주의점(토큰은 list·deploy만, `list`의 환경변수 `****` 마스킹, 환경변수 변경·운영 배포는 건별 승인). 단독 설치 가능 |

### UX 스킬 파이프라인

```
ux-scan → (보류) → ux-audit → ux-handoff
                ↘ ux-brief (회의·논쟁 시)
ux-evidence-nngroup (어디서든 근거 검색)
        ↘ ux-report (UXD 통합 기록)
```

**UXD** = UX Review Dossier (UX 통합 리뷰서). 판정: `ux-report/references/verdict-rubric.md`

NNG·휴리스틱 정본을 팀 지식 저장소에 두고 있다면 함께 참고한다(선택).

### 사업기획 스킬 파이프라인

```
biz-model-check (진단) → biz-revenue-design (수익 설계) → biz-hypothesis-test (검증)
```

각 스킬은 단독 설치해도 동작한다. 호출 예: "우리 사업 4칸 진단해줘", "수익모델 비교해줘", "가설 검증 계획 짜줘".

## 각 스킬별 사용법

공통: 설치 후 에이전트에게 자연어로 요청하면 해당 스킬이 쓰인다. 아래 호출 예는 각 스킬 `description`의 트리거 문구를 따른다.

### 테스트·마크업

#### test-scenario
- **언제:** 기능·업무 흐름을 `TS-*` 단위로 쪼개 테스트 맵을 만들 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@test-scenario -y`
- **호출:** "회원 가입 흐름 시나리오 테스트 문서 만들어줘"
- **입력→결과:** 흐름 이름(자연어) → `TS-*`마다 파일 1개 (`TS→TC` 트리 + 케이스 표, `docs/test-case/` 아래)
- **주의:** 문서만 쓴다. 테스트 실행·판정·결함 확정 없음, 판정 칸은 비움. 확정 못 한 항목은 `[확인 필요]`
- **먼저:** 만들기 전에 위험·요구·논리·품질 중 어디까지 만들지 한 번 묻는다(목표는 기본, 답이 없으면 목표만)
- **필수:** 케이스마다 `테스트 난이도`(쉬움·보통·어려움), `테스트 케이스 생성 기준`(목표·위험·요구·논리·품질 중 하나 이상, 빈칸이면 미완성), 파일마다 관점 점검 표(6가지 중 해당하는 칸만 케이스 ID로 적음)

#### test-case
- **언제:** `TC-*`를 10개 항목 고정 양식의 상세 TC로 펼칠 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@test-case -y`
- **호출:** "시나리오 파일의 TC 상세 테스트케이스 작성해줘"
- **입력→결과:** `test-scenario` 케이스 표의 `TC-*` (없이 단일 TC도 가능) → TC 문서들 + `INDEX.md`
- **주의:** 항목 9(실제 결과·판정)는 비운다. 항목을 합치거나 빼지 않고, 테스트는 실행하지 않는다
- **필수:** 1번 항목의 `테스트 난이도`·`테스트 케이스 생성 기준`(시나리오 표 값을 옮김, 빈칸이면 미완성)

#### test-scenario-full
- **언제:** 시나리오 1개 = md 1개에 모든 TC 상세까지 담고 싶을 때 (다른 스킬 없이 단독 사용)
- **설치:** `npx skills add yoerl/yoerl-agent-skills@test-scenario-full -y`
- **호출:** "장바구니 담기 시나리오를 TC 10개 항목까지 한 파일로 써줘"
- **입력→결과:** 흐름 이름 → `TS-*`마다 파일 1개 (케이스 요약표 + 모든 TC 10개 항목, 첫 줄에 `기준 SHA`)
- **주의:** TC를 별도 파일로 나누지 않는다. 실제 결과·판정 칸은 비움, 테스트 실행 없음
- **필수:** TC마다 `테스트 난이도`, `테스트 케이스 생성 기준`, 파일마다 관점 점검 표(6가지 중 해당하는 칸만)

#### test-design
- **언제:** 확정된 기획 시나리오로 테스트 시나리오·케이스를 설계할 때 (다른 스킬 없이 단독 사용)
- **설치:** `npx skills add yoerl/yoerl-agent-skills@test-design -y`
- **호출:** "이 흐름 테스트 시나리오와 케이스 설계해 줘" / "TC 만들기 전에 범위 물어봐 줘"
- **입력→결과:** 확정된 기획 시나리오 → 생성 범위 질문(목표 기본, 답이 없으면 목표만) → TS·TC 문서(생성 기준·난이도·우선순위, 판정 칸 비움) → 실행 담당 확인 뒤 확정
- **주의:** 실행·판정·집계는 하지 않는다. 기획 시나리오가 확정되기 전에는 쓰지 않고, 생성 기준이 빈 케이스는 확정하지 않는다

#### test-run
- **언제:** 확정된 테스트 케이스를 실행하고 결과·판정을 기록할 때 (다른 스킬 없이 단독 사용)
- **설치:** `npx skills add yoerl/yoerl-agent-skills@test-run -y`
- **호출:** "이 TC들 실행하고 판정해 줘" / "테스트 실행 범위 정해서 돌려줘"
- **입력→결과:** 확정된 케이스(번호·난이도) → 시작 전 확인 → `테스트 실행 범위` 질문(쉬움·보통만 / 어려움 포함 / 지정한 케이스만, 답이 없으면 쉬움·보통만) → 케이스별 폭별 결과와 판정 7종
- **주의:** 케이스 작성·집계·목표 달성은 하지 않는다. 약한 쪽 우선, 화면+서버 모두 맞아야 통과, 모사·API만은 통과 불가, 건너뛴 어려움은 `미실행`(통과 아님). 운영 실행·실제 돈·실데이터 변경은 사용자 승인 범위에서만

#### semantic-html
- **언제:** `div` 중심 마크업을 시맨틱 구조로 바꾸거나 중첩·접근성을 점검할 때 (JSX 포함)
- **설치:** `npx skills add yoerl/yoerl-agent-skills@semantic-html -y`
- **호출:** "이 마크업 시맨틱 HTML로 리팩터링해줘"
- **입력→결과:** HTML/JSX → 랜드마크·제목 구조 정리, 중첩 검증, WHATWG 링크를 단 수정 의견
- **주의:** 맞는 시맨틱 요소가 없으면 `div`/`span`도 허용. `main`은 문서당 1개, 제목 단계는 건너뛰지 않고, 폐기된 태그는 쓰지 않는다

### UX

#### ux-scan
- **언제:** PR·작은 UI 변경을 빠르게 게이트할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@ux-scan -y`
- **호출:** "이 변경 빠른 UX 리뷰 해줘"
- **입력→결과:** diff·스크린샷·URL·설명 → 휴리스틱 #1 #5 #9 #6 #2만 보고 **통과 / 보류 / 풀평가** 판정
- **주의:** Critical·Major만 기록하고 #번호와 심각도를 붙인다. 보류·풀평가면 `ux-audit`으로

#### ux-audit
- **언제:** 화면·플로우를 NN/G 10휴리스틱 + 44항 체크리스트로 전문가 점검할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@ux-audit -y`
- **호출:** "닐슨 44항으로 이 화면 점검해줘"
- **입력→결과:** 범위(Product / 대표 화면·플로우 / Device) → 44항 판정표, 휴리스틱별 미충족, 우선 개선 최대 5개
- **주의:** 사용자 테스트를 대신하지 못한다. 확인 못 한 항목은 `확인 못 함`으로 남긴다

#### ux-evidence-nngroup
- **언제:** UX 설계·리서치 근거로 nngroup.com 글이 필요할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@ux-evidence-nngroup -y`
- **호출:** "nngroup에서 모바일 내비게이션 근거 찾아줘"
- **입력→결과:** 질문 → `site:nngroup.com` 검색·본문 읽기 → 제목+링크가 달린 근거 요약과 우리 맥락 1문장
- **주의:** 한국어 질문도 영문으로 검색해 한국어로 요약한다. NNG는 보편 원칙이므로 도메인별 검증은 따로 필요

#### ux-brief
- **언제:** 회의에서 UX 쟁점을 결정해야 할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@ux-brief -y`
- **호출:** "햄버거 메뉴 유지 vs 전면 노출, 회의용 근거 1페이지 만들어줘"
- **입력→결과:** 쟁점 1문장 → 옵션 비교, 찬반 NNG 근거 표, 우리 맥락, 조건부 권고가 담긴 1페이지
- **주의:** 링크만 던지지 않고 표로 비교한다. 데이터가 없으면 다음 검증을 1줄로 남긴다

#### ux-handoff
- **언제:** 평가 결과를 개발·QA·기획에 나눠 전달할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@ux-handoff -y`
- **호출:** "점검 결과를 팀에 넘겨줘"
- **입력→결과:** 이슈 목록 또는 `ux-scan`/`ux-audit` 출력 → 화면 개발·QA·기획별 실행 문구 (이슈 1개는 역할 1개)
- **주의:** 평가 표를 그대로 붙이지 않고 역할별 액션만 쓴다. QA에는 시나리오 제안만 하며, 봇 전송은 선택이고 보내기 전에 확인한다

#### ux-report
- **언제:** UX 근거·스캔·평가·결정·handoff를 한 파일(UXD)로 묶을 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@ux-report -y`
- **호출:** "이 화면 UX 통합 리뷰서 써줘"
- **입력→결과:** Product / Task / Device / User Group → `docs/ux/dossiers/{task-slug}-{YYYY-MM-DD}.md` 형태의 통합 문서와 판정
- **주의:** 양식과 판정 기준은 `references/`(`template.md`, `verdict-rubric.md`)를 따른다. 정보가 없으면 Task 하나만 물어본다

### 사업기획

#### biz-model-check
- **언제:** 사업 구조의 빈칸·약점·어긋남을 찾을 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@biz-model-check -y`
- **호출:** "우리 사업 4칸 진단해줘"
- **입력→결과:** 사업 설명 (최소 "누구에게 무엇을 주는가" 한 문장) → 4칸 진단표, 칸 사이 불일치, 먼저 손댈 3가지
- **주의:** 모르는 것을 채우지 않는다. 항목마다 `확인`·`주장`·`빈칸`을 표시하고 시장 수치는 출처가 있을 때만 쓴다

#### biz-revenue-design
- **언제:** 수익모델을 비교하고 필요한 손님 수를 계산할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@biz-revenue-design -y`
- **호출:** "구독이 나아 수수료가 나아? 손님 몇 명이면 돼?"
- **입력→결과:** 손님 집단·제공물·월 고정비·목표 월이익·알고 있는 수치 → 비교표, 낮음·기본·높음 손님 수, 요금안 초안
- **주의:** 모르는 수치는 `가정`으로 표시한다. 요금안은 초안이며 공개·적용은 사용자가 결정한다

#### biz-hypothesis-test
- **언제:** 가장 위험한 가정부터 작게 검증하고 싶을 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@biz-hypothesis-test -y`
- **호출:** "가설 검증 계획 짜줘"
- **입력→결과:** 사업 설명 또는 가정 목록, 가능한 기간·돈·접촉 대상 → 검증 계획서 (반증 가능한 가설, 인터뷰 질문, 작은 시험, 통과 기준)
- **주의:** 결과 칸은 비워 둔다. 결과를 본 뒤 통과 기준을 낮추지 않고, 연락·광고·결제 수취는 사용자 승인 후에 한다

### 업무 설계

#### estc-card
- **언제:** 업무 한 건의 상태·변화·규칙을 ESTC 카드로 정리하거나, 기존 설계를 점검하거나, ESTC로 만들 대상을 고를 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@estc-card -y`
- **호출:** "ESTC 카드 만들어 줘" / "이 설계 점검해 줘" / "ESTC로 만들 만한 업무가 뭐야"
- **입력→결과:** 업무 설명·코드·문서 → 모드에 따라 카드, 점검 결과, 또는 후보 순위표와 추천 (확인 질문 3개 이하)
- **주의:** 문서만 만든다. 승인·실행·데이터·코드 변경은 하지 않는다. 담당자·기한·금액을 지어내지 않고 모르는 값은 `[모름 U번호]`로 표시하며, 카드는 사람이 승인하기 전까지 `초안`이다

#### estc-modeling
- **언제:** 업무 하나를 대상·상태·전이·제약으로 정리해 ESTC 업무 카드 초안을 처음부터 쓸 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@estc-modeling -y`
- **호출:** "주문 취소 업무를 ESTC로 정리해 줘" / "가드와 제약 구분해서 전이표 만들어 줘"
- **입력→결과:** 업무 설명·코드·문서 → 대상 → 상태 → 전이 → 제약 순서의 업무 카드 초안(맨 위 요약 다섯 줄, 열린 질문, 모름 표시)
- **주의:** 문서만 만든다. 승인·실행·데이터 변경은 하지 않고 담당자·기한·금액을 지어내지 않는다. 카드는 사람이 확정하기 전까지 `초안`이다. 특정 책의 내용을 설명하는 질문은 범위 밖

### 평가

#### eval-harness
- **언제:** 공개 벤치마크(hellaswag·gsm8k 등)로 모델·체크포인트를 같은 조건에서 비교할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@eval-harness -y`
- **호출:** "lm-eval로 이 모델 hellaswag 점수 재줘" / "벤치마크 돌리는 법 알려줘"
- **입력→결과:** 모델·과제 → 설치·실행 명령, 작게 먼저 확인하는 절차, 결과 읽기와 보고 항목
- **주의:** 옵션은 버전마다 달라 `-h`가 우선. 원격 코드 실행·외부 게시·대용량 실행은 승인 뒤에만. 작은 표본 점수를 성능 수치로 보고하지 않는다

#### prompt-eval
- **언제:** 프롬프트 버전·모델을 자동으로 비교하거나 출력 형식·품질을 반복 점검할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@prompt-eval -y`
- **호출:** "promptfoo로 프롬프트 두 버전 비교해 줘" / "출력이 JSON인지 자동 확인"
- **입력→결과:** 프롬프트·모델·테스트 입력 → 설정 파일 뼈대, assertion 선택, 실행·결과 읽기, CI 기준
- **주의:** 모델 호출은 외부로 나간다(개인정보 주의). API 키는 환경변수로만. LLM 판정자 점수만으로 결론 내지 않는다

#### skill-eval
- **언제:** 스킬이 맞게 동작하는지, 필요한 때 켜지는지 평가할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@skill-eval -y`
- **호출:** "이 스킬 evals.json 만들고 평가해 줘" / "description이 제대로 켜지는지 봐 줘"
- **입력→결과:** 스킬 폴더 → 문제 설계, 실행·채점 절차, 실패 원인 분리와 재실행, 트리거 평가, 기록 양식
- **주의:** 서브에이전트에게 정답을 보이지 않고 채점은 별도로 한다. 외부 평가 도구의 문장·스크립트를 그대로 옮기지 않는다

### 지식 정리

#### llm-wiki
- **언제:** 자료가 계속 늘 때 에이전트가 위키로 쌓아 두고 질문·점검까지 하게 하고 싶을 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@llm-wiki -y`
- **호출:** "위키 만들어 줘" / "이 문서 위키에 추가해 줘" / "위키 점검해 줘"
- **입력→결과:** 폴더·주제·원본 위치 → `raw/`·`wiki/`(index·log)·스키마 파일, 자료별 요약 페이지와 갱신 목록
- **주의:** 원본은 읽기만 하고 삭제·병합은 승인 뒤. 비밀값·개인정보는 위키에 쓰지 않는다. 모순은 덮어쓰지 않고 양쪽을 표시

### 배포

#### cloudtype-cli
- **언제:** Cloudtype에 `ctype`로 배포하거나 상태·로그를 확인하고 터미널에 접속할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@cloudtype-cli -y`
- **호출:** "ctype로 배포해 줘" / "클라우드타입 로그 보는 법 알려줘" / "ctype apply 전에 뭘 확인해야 해?"
- **입력→결과:** 대상 프로젝트·배포환경과 배포 설정 → 확인된 대상, 승인 요청, 적용 여부(`applied`·`deploying`) 보고
- **주의:** 토큰 로그인은 list·deploy만 되고 logs·terminal은 거부된다. `ctype list`는 환경변수 값을 `****`로 가리므로 조회 결과를 그대로 apply하지 않는다. 환경변수 변경·운영 배포·터미널 접속은 건별 승인, 비밀값은 출력·기록하지 않는다

## 외부 스킬 (함께 쓰면 좋은 것)

이 저장소에 포함하지 않은 다른 사람의 공개 스킬이다. 코드·문장을 복사하지 않고 안내만 한다.

#### karpathy-llm-wiki
- **저장소:** [Astro-Han/karpathy-llm-wiki](https://github.com/Astro-Han/karpathy-llm-wiki) · MIT 라이선스(저장소 표기)
- **한 줄:** 원본(`raw/`)을 위키 페이지(`wiki/`)로 컴파일하고, 인용과 함께 답하고, 위키를 점검하는 LLM 위키 스킬
- **설치:** `npx add-skill Astro-Han/karpathy-llm-wiki` (해당 저장소 README의 설치 안내 기준, 확인일 2026-12-15)
- **우리 `llm-wiki`와의 차이(해당 저장소 README·SKILL.md 기준):** `llm-wiki`는 스크립트 없이 문서만 있는 안내 스킬이다. 이쪽은 `scripts/check_evidence.py`(위키의 숫자·날짜·인용이 원본에 그대로 있는지 확인하는 실행 파일)와 `references/` 양식 파일을 함께 가진다. **설치한 뒤 실행하기 전에 스크립트와 SKILL.md 내용을 직접 확인한다.**
- **고르는 기준:** 실행 파일 없이 규칙만 따르게 하려면 `llm-wiki`, 숫자·날짜·인용의 원본 일치를 스크립트로 자동 점검하려면 이쪽을 쓴다.
- **[확인 필요]** 이 저장소의 스크립트를 실제로 실행해 보지는 않았다. 설치 명령과 동작은 해당 저장소 안내가 우선이다.

#### anthropics/skills
- **저장소:** [anthropics/skills](https://github.com/anthropics/skills) — 공식 공개 Agent Skills 저장소
- **라이선스:** 해당 README는 "많은 스킬이 Apache 2.0"이라 밝히고, 문서 스킬(`docx`·`pdf`·`pptx`·`xlsx`)도 같은 표기다. 다만 저장소 루트에 LICENSE 파일이 없다(GitHub 라이선스 정보 없음). **쓰려는 스킬 폴더마다 라이선스를 직접 확인한다.**
- **설치(해당 README 기준, 확인일 2026-12-15):** Claude Code에서 `/plugin marketplace add anthropics/skills` 다음 `/plugin install document-skills@anthropic-agent-skills` 또는 `/plugin install example-skills@anthropic-agent-skills`
- **`npx skills`로 보기:** `npx skills add anthropics/skills --list`가 스킬 목록을 보여 주는 것까지 확인했다. 해당 README에 `npx skills add anthropics/skills@<스킬명>` 형식은 적혀 있지 않아 **[확인 필요]**(우리 저장소와 같은 CLI 형식이지만 그 저장소로 설치까지는 실행하지 않았다).
- **대표 스킬(폴더에 실제로 있는 것):** `skill-creator`(스킬 만들기·평가), `mcp-builder`(MCP 서버 만들기), `webapp-testing`(웹 앱 테스트), `frontend-design`(프런트엔드 화면 설계), `docx`·`pdf`·`pptx`·`xlsx`(문서 다루기)
- **우리 `skill-eval`과의 관계:** `skill-eval`은 이 저장소의 스킬 구조와 평가 흐름 개념을 참고해 직접 쓴 절차다(원문·스크립트 복사 없음). 해당 저장소의 스킬을 쓰기 전에 `skill-eval`로 직접 평가해 볼 수 있다.

## harness_culwonder와의 관계

동일 워크플로가 [harness_culwonder](https://github.com/CulWonder/harness_culwonder)에 **CulWonder 전용으로 래핑**되어 있다:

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
- `eval-harness`: [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)(MIT) 공개 문서를 근거로 직접 쓴 안내
- `prompt-eval`: [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)(MIT) 공개 문서를 근거로 직접 쓴 안내
- `llm-wiki`: Karpathy의 공개 아이디어 문서 [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)의 개념(원본·위키·스키마, ingest·query·lint)을 참고해 직접 쓴 절차(라이선스 표기 없어 원문 복사 없음)
- `skill-eval`: [anthropics/skills](https://github.com/anthropics/skills)의 스킬 구조·평가 흐름 개념을 참고해 직접 쓴 절차(원문·스크립트 복사 없음)
- `semantic-html`: harness_culwonder `skills/semantic-html/` (SKILL.md, references/*, evals)에서 복사 (MIT)