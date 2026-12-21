# yoerl-agent-skills

회사·CulWonder 하네스와 **독립**인 에이전트 스킬 모음. 테스트 시나리오·상세 TC·시나리오 풀 문서·시맨틱 HTML·UX 리뷰 워크플로를 [Cursor Skills](https://cursor.com/docs/agent/skills) 형식으로 제공한다.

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
npx skills add yoerl/yoerl-agent-skills@ux-report -y
npx skills add yoerl/yoerl-agent-skills@ux-audit -y
npx skills add yoerl/yoerl-agent-skills@world-model-canvas -y
npx skills add yoerl/yoerl-agent-skills@estc-card -y
npx skills add yoerl/yoerl-agent-skills@cloudtype-cli -y
npx skills add yoerl/yoerl-agent-skills@eval-harness -y
npx skills add yoerl/yoerl-agent-skills@prompt-eval -y
npx skills add yoerl/yoerl-agent-skills@skill-eval -y
# 외부 스킬(다른 저장소, 설치 후 실행 전 내용 확인 — 아래 '외부 스킬' 절 참고)
npx add-skill Astro-Han/karpathy-llm-wiki
# 외부 스킬(공식 공개 저장소, 목록만 보기 — 설치는 스킬을 골라서)
npx skills add anthropics/skills --list
# 외부 스킬(공식 공개 저장소, 로컬 웹 앱 테스트 — 설치 전 내용 확인)
npx skills add anthropics/skills@webapp-testing
# 외부 스킬(다른 저장소, 목록만 보기 — 설치는 스킬을 골라서)
npx skills add obsidianmd/obsidian-skills --list
# 외부 스킬(다른 저장소, 한글 AI 문체 윤문 — 설치 전 내용 확인, 목록만 보기)
npx skills add epoko77-ai/im-not-ai --list
```

## 이름 규칙

UX 스킬 이름은 `ux-{하는 일}`을 따르며, 특정 출처에만 기대는 스킬은 출처를 뒤에 붙인다 (`ux-{하는 일}-{출처}`). 테스트 스킬 이름은 `test-{하는 일}`을 따른다 (`test-scenario`·`test-case`·`test-scenario-full`·`test-design`·`test-run`). 업무 설계 스킬은 하는 일을 그대로 쓴다 (`world-model-canvas`). 특정 도구의 CLI 사용 스킬은 `{도구}-cli`를 따른다 (`cloudtype-cli`). 평가 도구·방법 스킬은 대상 이름을 그대로 쓴다 (`eval-harness`·`prompt-eval`·`skill-eval`).

| 예전 이름 | 새 이름 |
|----------|---------|
| `quick-scan`, `ux-scan` | `ux-audit` (빠른 게이트) |
| `heuristic-checklist-nngroup` | `ux-audit` |
| `nngroup` | `ux-evidence-nngroup` |
| `evidence-brief`, `ux-brief` | `ux-evidence-nngroup` (회의용 브리프) |
| `handoff-pack`, `ux-handoff` | `ux-report` (역할별 전달) |
| `ux-review-dossier` | `ux-report` |

## 스킬 목록

| 스킬 | 설명 |
|------|------|
| **test-scenario** | `TS-*`당 파일 1개 — `TS→TC` 트리·케이스 표. 실행·판정·하위 TS 없음. 양식 스킬(작성 규칙 정본: `test-design`). 케이스마다 필수 칸 **테스트 케이스 생성 기준**(목표·위험·요구·논리·품질 5가지 기준 중 하나 이상)과 **테스트 난이도**(쉬움·보통·어려움), 만들기 전 **생성 범위 질문**(목표는 기본), **관점 점검** 표(해당하는 칸만), 우선순위 P1~P3 정의 |
| **test-case** | 10개 항목 고정 양식의 상세 TC. 시나리오 **케이스 표**의 `TC-*` ID와 연동. 양식 스킬(작성 규칙 정본: `test-design`). 필수 칸 **테스트 케이스 생성 기준** 포함 |
| **test-scenario-full** | **시나리오 1개 = md 파일 1개.** 그 파일에 시나리오 정보 + 케이스 요약표 + **모든 TC 상세**(목적·유형·우선순위·전제·입력·절차·기대 결과·실행 결과 칸). 필수 칸 **테스트 케이스 생성 기준**·**관점 점검** 표(해당하는 칸만) 포함. 양식 스킬(작성 규칙 정본: `test-design`). 단독 설치 가능 |
| **test-design** | 기획 시나리오 확정 뒤 **TS·TC를 문서로 설계.** 생성 범위 먼저 묻기(목표 기본), 케이스마다 `테스트 케이스 생성 기준`·`테스트 난이도`, **세 칸 쓰기 규칙**(사전 조건·입력 / 절차 / 기대 결과를 실행 담당이 질문 없이 따라 할 수 있게), 확정 전 실행 담당 확인, 확정 조건. 실행·판정은 하지 않음. 단독 설치 가능 |
| **test-run** | 확정된 TC를 **실행하고 케이스별 판정을 기록.** 시작 전 한 장(폭 예외·한 브라우저 두 계정·외부 응답 대체·시작 조건), 난이도별 `테스트 실행 범위` 질문, 판정 7종·약한 쪽 우선 규칙, 브라우저 자동화 실행의 기록·판정(실행 방식·증거·도구 오류 구분). 실행이 끝나면 결과 문서(`결과-YYYY-MM-DD.md`, 비통과 먼저)를 만든다. 집계·목표 달성은 다루지 않음. 단독 설치 가능 |
| **semantic-html** | WHATWG HTML 카탈로그 + tiered 절차 (A/B/C 참조)로 시맨틱 마크업·리팩터링 |
| **ux-audit** | NN/G 10휴리스틱 UI 점검, 모드 2개 — **빠른 게이트**: PR·작은 변경용 5휴리스틱 얕은 스캔, 통과/보류/풀평가 (에이전트 시간 강제 없음) / **전체 평가**: NN/G 10휴리스틱 정본 + **44항** 체크리스트 — 전문가 휴리스틱 점검. 게이트가 보류·풀평가면 전체 평가로 이어간다. (`ux-scan`은 이 스킬의 빠른 게이트로 통합됨) |
| **ux-evidence-nngroup** | NNG 근거, 모드 2개 — **근거 요약**: nngroup.com `site:` 검색 + 아티클 fetch·요약·맥락 검증 / **회의용 1페이지 브리프**: 쟁점, NNG 찬반, 권고 — 쟁점·옵션 비교·설득 요청일 때. (`ux-brief`는 이 스킬의 브리프 모드로 통합됨) |
| **ux-report** | 모드 2개 — **UX 통합 리뷰서 (UXD)**: 근거·빠른 게이트·전체 평가·결정·전달 결과 + 판정 기준을 한 md에 통합 / **역할별 전달만**: 평가 결과를 화면개발·QA·기획 handoff 문구로 분해("팀에 넘겨줘"면 리뷰서 없이). (`ux-handoff`는 이 스킬의 전달 모드로 통합됨) |
| **world-model-canvas** | 질문으로 업무 정보를 구체화해 **세 층 열한 칸 월드 모델 캔버스만** 작성. 확인·추정·확인 필요를 구분하고 칸 사이 연결과 모순을 점검. 카드 작성·후보 선정은 하지 않음. 단독 설치 가능. |
| **estc-card** | 기존 캔버스로 카드 작성, 캔버스 없이 정보만으로 카드 초안 작성, 또는 질문으로 캔버스를 만든 뒤 캔버스+카드 초안 작성. ESTC 카드 후보의 선정·평가도 담당. 정책 확정·승인·실행·외부 등록은 하지 않음. |
| **eval-harness** | EleutherAI lm-evaluation-harness로 공개 벤치마크를 돌리는 안내 — 백엔드 설치, 과제 고르기, 로컬·API 모델 실행, 샘플 저장, 결과 읽기와 과대 해석 주의. 단독 설치 가능 |
| **prompt-eval** | promptfoo로 프롬프트·모델 출력을 점검하는 안내 — 설정 파일, A/B 비교, JSON 검증, LLM 판정자 주의, CI 품질 기준. 단독 설치 가능 |
| **skill-eval** | 스킬 평가 설계·실행 절차 — evals.json, 깨끗한 서브에이전트·정답 미공개·별도 채점, 통과/실패/미확인, 원인 분리·재실행, 트리거 평가. 단독 설치 가능 |
| **cloudtype-cli** | Cloudtype CLI(`ctype`) 설치·로그인·배포(`apply`)·로그·터미널 접속 사용법과 주의점(토큰은 list·deploy만, `list`의 환경변수 `****` 마스킹, 환경변수 변경·운영 배포는 건별 승인). 단독 설치 가능 |

### UX 스킬 파이프라인

```
ux-audit 빠른 게이트 → (보류·풀평가) → ux-audit 전체 평가 → ux-report 역할별 전달
                     ↘ ux-evidence-nngroup 회의용 브리프 (회의·논쟁 시)
ux-evidence-nngroup 근거 요약 (어디서든 근거 검색)
        ↘ ux-report 통합 리뷰서 (UXD 통합 기록)
```

**UXD** = UX Review Dossier (UX 통합 리뷰서). 판정: `ux-report/references/verdict-rubric.md` · 역할별 전달 규칙: `ux-report/references/handoff.md`

NNG·휴리스틱 정본을 팀 지식 저장소에 두고 있다면 함께 참고한다(선택).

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
- **선택 칸:** 브라우저 자동화 도구로 옮기기 쉽게 화면 폭·로컬 실행(실행 명령·주소)·자동화(가능·가능(준비는 사람)·일부·불가)를 적을 수 있다. `가능(준비는 사람)`은 준비만 사람 몫일 때, `일부`는 절차·확인 중에 사람만 할 수 있는 것(주소·접근 방법이 문서에 없는 화면 밖 확인, 사람이 하는 뒷정리)이 있을 때이고, `일부`·`불가`는 사람 몫인 단계 번호를 함께 적는다. 결과에 영향을 줄 때만 적고, 확정 조건은 아니다

#### test-run
- **언제:** 확정된 테스트 케이스를 실행하고 결과·판정을 기록할 때 (다른 스킬 없이 단독 사용)
- **설치:** `npx skills add yoerl/yoerl-agent-skills@test-run -y`
- **호출:** "이 TC들 실행하고 판정해 줘" / "테스트 실행 범위 정해서 돌려줘"
- **입력→결과:** 확정된 케이스(번호·난이도) → 시작 전 확인 → `테스트 실행 범위` 질문(쉬움·보통만 / 어려움 포함 / 지정한 케이스만, 답이 없으면 쉬움·보통만) → 케이스별 폭별 결과와 판정 7종 → 결과 문서(먼저 볼 것·케이스별 표·비통과 상세·남은 상태·설계에 돌려줄 것)
- **주의:** 케이스 작성·집계·목표 달성은 하지 않는다. 약한 쪽 우선, 화면+서버 모두 맞아야 통과, 모사·API만은 통과 불가(`폭 해당 없음`이 명시된 서버·API 전용 케이스는 예외), 건너뛴 어려움은 `미실행`(통과 아님), 일부라도 실행했으면 `차단`이 아니라 `미확인`, 사전 조건 미준비로 실행하지 못하면 `차단`(안 된 사전 조건·알게 된 방법·풀 담당·돌아갈 시작 조건 4가지를 적고 '준비 안 됨' 같은 뭉뚱그린 말은 안 됨), 도구·스크립트 오류는 제품 결함(`실패`)이 아니다. 운영 실행·실제 돈·실데이터 변경은 사용자 승인 범위에서만

#### semantic-html
- **언제:** `div` 중심 마크업을 시맨틱 구조로 바꾸거나 중첩·접근성을 점검할 때 (JSX 포함)
- **설치:** `npx skills add yoerl/yoerl-agent-skills@semantic-html -y`
- **호출:** "이 마크업 시맨틱 HTML로 리팩터링해줘"
- **입력→결과:** HTML/JSX → 랜드마크·제목 구조 정리, 중첩 검증, WHATWG 링크를 단 수정 의견
- **주의:** 맞는 시맨틱 요소가 없으면 `div`/`span`도 허용. `main`은 문서당 1개, 제목 단계는 건너뛰지 않고, 폐기된 태그는 쓰지 않는다

### UX

**통합 안내:** `ux-brief`는 `ux-evidence-nngroup`(회의용 브리프 모드), `ux-scan`은 `ux-audit`(빠른 게이트 모드), `ux-handoff`는 `ux-report`(역할별 전달 모드)로 통합됐다. 이전 이름을 설치했다면 남는 스킬을 새로 설치한다(이미 설치한 사본은 그대로 남는다).

#### ux-audit
- **언제:** PR·작은 UI 변경을 빠르게 게이트할 때(빠른 게이트), 화면·플로우를 NN/G 10휴리스틱 + 44항 체크리스트로 전문가 점검할 때(전체 평가)
- **설치:** `npx skills add yoerl/yoerl-agent-skills@ux-audit -y`
- **호출:** "이 변경 빠른 UX 리뷰 해줘"(빠른 게이트) / "닐슨 44항으로 이 화면 점검해줘"(전체 평가)
- **입력→결과:** 빠른 게이트는 diff·스크린샷·URL·설명 → 휴리스틱 #1 #5 #9 #6 #2만 보고 **통과 / 보류 / 풀평가** 판정. 전체 평가는 범위(Product / 대표 화면·플로우 / Device) → 44항 판정표, 휴리스틱별 미충족, 우선 개선 최대 5개
- **주의:** 게이트는 Critical·Major만 기록하고 #번호와 심각도를 붙이며, 보류·풀평가면 전체 평가로 이어간다. 게이트 판정과 44항 항목 판정(예/부분/아니오/해당 없음/확인 못 함)은 층위가 다르다. 사용자 테스트를 대신하지 못하고, 확인 못 한 항목은 `확인 못 함`으로 남긴다

#### ux-evidence-nngroup
- **언제:** UX 설계·리서치 근거로 nngroup.com 글이 필요할 때(근거 요약), 회의에서 UX 쟁점을 결정해야 할 때(회의용 1페이지 브리프)
- **설치:** `npx skills add yoerl/yoerl-agent-skills@ux-evidence-nngroup -y`
- **호출:** "nngroup에서 모바일 내비게이션 근거 찾아줘"(근거 요약) / "햄버거 메뉴 유지 vs 전면 노출, 회의용 근거 1페이지 만들어줘"(브리프)
- **입력→결과:** 근거 요약은 질문 → `site:nngroup.com` 검색·본문 읽기 → 제목+링크가 달린 근거 요약과 우리 맥락 1문장. 브리프는 쟁점 1문장 → 옵션 비교, 찬반 NNG 근거 표, 우리 맥락, 조건부 권고가 담긴 1페이지
- **주의:** 한국어 질문도 영문으로 검색해 한국어로 요약한다. NNG는 보편 원칙이므로 도메인별 검증은 따로 필요. 브리프는 링크만 던지지 않고 표로 비교하며, 데이터가 없으면 다음 검증을 1줄로 남긴다

#### ux-report
- **언제:** UX 근거·스캔·평가·결정·handoff를 한 파일(UXD)로 묶을 때(통합 리뷰서), 평가 결과를 개발·QA·기획에 나눠 전달만 할 때(역할별 전달)
- **설치:** `npx skills add yoerl/yoerl-agent-skills@ux-report -y`
- **호출:** "이 화면 UX 통합 리뷰서 써줘"(통합 리뷰서) / "점검 결과를 팀에 넘겨줘"(역할별 전달 — 리뷰서 없이)
- **입력→결과:** 통합 리뷰서는 Product / Task / Device / User Group → `docs/ux/dossiers/{task-slug}-{YYYY-MM-DD}.md` 형태의 통합 문서와 판정. 역할별 전달은 이슈 목록 또는 `ux-audit` 출력 → 화면 개발·QA·기획별 실행 문구 (이슈 1개는 역할 1개)
- **주의:** 양식·판정 기준·전달 규칙은 `references/`(`template.md`, `verdict-rubric.md`, `handoff.md`)를 따른다. 리뷰서 정보가 없으면 Task 하나만 물어본다. 전달은 평가 표를 그대로 붙이지 않고 역할별 액션만 쓴다. QA에는 시나리오 제안만 하며, 봇 전송은 선택이고 보내기 전에 확인한다

### 업무 설계

#### world-model-canvas
- **언제:** 업무 정보를 질문으로 구체화해 월드 모델 캔버스 11칸을 작성할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@world-model-canvas -y`
- **호출:** "이 업무 정보를 질문으로 구체화해 월드 모델 캔버스로 만들어 줘"
- **입력→결과:** 업무 설명·자료 → 확인·추정·확인 필요를 표시한 11칸 캔버스와 관계·모순 점검
- **주의:** 결과는 캔버스만이다. ESTC 카드 작성과 카드 후보 평가·선정은 `estc-card`에서 한다. 미정 정책을 확정하지 않는다.

#### estc-card
- **언제:** 기존 캔버스에서 카드 작성, 캔버스 없이 카드 초안 작성, 캔버스 질문부터 카드까지 만들기, 또는 ESTC 카드 후보를 선정·평가할 때
- **설치:** `npx skills add yoerl/yoerl-agent-skills@estc-card -y`
- **호출:** "이 업무 정보만으로 ESTC 카드 초안 써줘" / "질문으로 캔버스를 채우고 카드까지 작성해 줘" / "이 후보 중 ESTC 카드로 만들 업무를 추천해 줘"
- **입력→결과:** 업무 설명·자료·선택적 캔버스 또는 후보 목록 → 확인/추정/모름이 구분된 카드 초안과 점검, 선택적으로 캔버스+카드, 또는 후보 비교와 추천
- **주의:** 정책은 확정하지 않고 책 사례를 실제 규칙으로 만들지 않는다. 코드·데이터 변경 및 외부 knowledge 등록은 하지 않는다. `estc-card`의 캔버스 질문 경로는 캔버스+카드 초안을 내며, 캔버스만 필요하면 `world-model-canvas`를 사용한다. 두 스킬은 각각 단독 설치할 수 있다.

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
- **특징(해당 저장소 README·SKILL.md 기준):** `scripts/check_evidence.py`(위키의 숫자·날짜·인용이 원본에 그대로 있는지 확인하는 실행 파일)와 `references/` 양식 파일을 함께 가진다. **설치한 뒤 실행하기 전에 스크립트와 SKILL.md 내용을 직접 확인한다.**
- **[확인 필요]** 이 저장소의 스크립트를 실제로 실행해 보지는 않았다. 설치 명령과 동작은 해당 저장소 안내가 우선이다.

#### anthropics/skills
- **저장소:** [anthropics/skills](https://github.com/anthropics/skills) — 공식 공개 Agent Skills 저장소
- **라이선스:** 해당 README는 "많은 스킬이 Apache 2.0"이라 밝히고, 문서 스킬(`docx`·`pdf`·`pptx`·`xlsx`)도 같은 표기다. 다만 저장소 루트에 LICENSE 파일이 없다(GitHub 라이선스 정보 없음). **쓰려는 스킬 폴더마다 라이선스를 직접 확인한다.**
- **설치(해당 README 기준, 확인일 2026-12-15):** Claude Code에서 `/plugin marketplace add anthropics/skills` 다음 `/plugin install document-skills@anthropic-agent-skills` 또는 `/plugin install example-skills@anthropic-agent-skills`
- **`npx skills`로 보기:** `npx skills add anthropics/skills --list`가 스킬 목록을 보여 주는 것까지 확인했다. `npx skills add anthropics/skills@webapp-testing --list`는 `@webapp-testing`을 스킬 지정으로 읽고 목록에 `webapp-testing`이 나오는 것까지 확인했다(확인일 2026-12-16, 설치는 실행하지 않았다). 해당 README에는 이 형식이 적혀 있지 않다.
- **webapp-testing:** 폴더의 SKILL.md 설명 기준으로 Playwright로 로컬 웹 앱의 기능 확인·UI 동작 디버깅·브라우저 스크린샷·브라우저 로그 확인을 돕는 스킬이다(폴더에 `scripts/with_server.py`와 `examples`가 있다, 확인일 2026-12-16). 우리 `test-run`은 확정된 케이스를 실행·판정하는 절차이고, 이 스킬은 브라우저를 자동으로 조작하는 도구 쪽이라 서로 대체하지 않는다. 쓰기 전에 SKILL.md와 LICENSE.txt를 직접 확인한다.
- **test-design 결과물을 webapp-testing으로 옮길 때(SKILL.md 기준, 확인일 2026-12-21):** 로컬 실행(실행 명령·포트) → `scripts/with_server.py`의 `--server`·`--port`, `[버튼]`·`' '` 문구 → SKILL.md가 권하는 `text=`·`role=` 선택자로 찾기, 기본 기다림·단계별 최대 기다림 → `page.wait_for_selector()` 같은 기다림. `(… 담당)` 단계도 문서에 조회 주소와 접근 값 이름이 있으면 스크립트가 직접 할 수 있다(값은 환경변수 같은 스크립트 변수로 받는다). 주소·접근 방법이 문서에 없는 화면 밖 확인이나 사람만 할 수 있는 뒷정리가 있으면 그 케이스는 `자동화: 일부`, 준비만 사람이면 `가능(준비는 사람)`이다. 화면 폭 → 브라우저 창 크기, 적어 둔 값 → 스크립트 변수는 SKILL.md에 없는 Playwright 일반 기능이다.
- **대표 스킬(폴더에 실제로 있는 것):** `skill-creator`(스킬 만들기·평가), `mcp-builder`(MCP 서버 만들기), `webapp-testing`(웹 앱 테스트), `frontend-design`(프런트엔드 화면 설계), `docx`·`pdf`·`pptx`·`xlsx`(문서 다루기)
- **우리 `skill-eval`과의 관계:** `skill-eval`은 이 저장소의 스킬 구조와 평가 흐름 개념을 참고해 직접 쓴 절차다(원문·스크립트 복사 없음). 해당 저장소의 스킬을 쓰기 전에 `skill-eval`로 직접 평가해 볼 수 있다.

#### obsidianmd/obsidian-skills
- **저장소:** [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) · MIT 라이선스(저장소 표기)
- **한 줄:** 에이전트가 Obsidian과 Markdown·Bases·JSON Canvas 같은 열린 형식을 다루도록 가르치는 스킬 모음(저장소 설명 기준)
- **설치(해당 README 기준, 확인일 2026-12-15):** Claude Code 터미널에서 `claude plugin marketplace add obsidianmd/obsidian-skills` 다음 `claude plugin install obsidian@obsidian-skills`, 세션 안에서는 `/plugin marketplace add obsidianmd/obsidian-skills` 다음 `/plugin install obsidian@obsidian-skills`. Codex·Antigravity 등 다른 도구의 설치법은 해당 README를 본다.
- **`npx skills`로 보기:** `npx skills add obsidianmd/obsidian-skills --list`가 스킬 목록을 보여 주는 것까지 확인했다(설치는 실행하지 않았다).
- **스킬(`plugins/obsidian/skills/`에 실제로 있는 것):** `obsidian-markdown`, `obsidian-bases`, `json-canvas`, `obsidian-cli`, `obsidian-headless`, `defuddle`, `knap`
- **우리 스킬과의 관계:** 이 저장소에는 Obsidian을 다루는 스킬이 없어 겹치지 않는다. 해당 스킬을 쓰기 전에 SKILL.md 내용을 직접 확인한다.

#### epoko77-ai/im-not-ai (humanize-korean)
- **저장소:** [epoko77-ai/im-not-ai](https://github.com/epoko77-ai/im-not-ai) · MIT 라이선스(저장소 표기)
- **한 줄:** AI가 쓴 한글을 사람 글처럼 윤문하는 에이전트 스킬(Claude Code·Codex CLI·Gemini CLI·GitHub Copilot CLI 지원, 저장소 설명 기준). README 제목은 'Humanize KR — 한글 AI 티 제거기', 스킬 이름은 `humanize-korean`이다.
- **설치(해당 [README](https://github.com/epoko77-ai/im-not-ai#설치-install) 기준, 확인일 2026-12-16):** Claude Code는 `/plugin marketplace add epoko77-ai/im-not-ai` 다음 `/plugin install humanize-korean@im-not-ai`. GitHub Copilot CLI·Gemini CLI·클론 후 `./install.sh`·웹앱 ZIP 등 다른 방법은 해당 README를 본다.
- **`npx skills`로 보기:** `npx skills add epoko77-ai/im-not-ai --list`가 스킬 4개(`humanize`, `humanize-korean`, `humanize-redo`, `humanize-scan`)의 목록을 보여 주는 것까지 확인했다(설치는 실행하지 않았다).
- **구성(저장소 루트에 실제로 있는 것):** `skills/`(위 4개), `agents/`(`humanize-diagnostician`, `humanize-finalizer`, `humanize-monolith`, `korean-ai-tell-taxonomist`), `commands/`, 선택 부속 스킬 `extras/skills/commit-ko`
- **주의:** 저장소에 `install.sh`·`update.sh`·`uninstall.sh`, `scripts/`, `.githooks/` 같은 셸 스크립트·실행 파일이 있다. **설치한 뒤 실행하기 전에 스크립트와 SKILL.md 내용을 직접 확인한다.**
- **우리 스킬과의 관계:** 이 저장소에는 한국어 AI 문체를 윤문하는 스킬이 없어 겹치지 않는다.

#### heilcheng/awesome-agent-skills (Writing & Storytelling)
- **목록:** [heilcheng/awesome-agent-skills — Writing & Storytelling](https://github.com/heilcheng/awesome-agent-skills#writing--storytelling) · 여러 에이전트 스킬을 모아 둔 큐레이션 목록(목록 저장소의 라이선스는 확인하지 않았다)
- **한 줄:** 글쓰기·소설·연구 논문·공문서 작성용 스킬 4개(`danjdewhurst/story-skills`, `manavmishra/ZeroSlop`, `federicodeponte/autonomous-research`, `duyunzhoudyz/gongwen`)가 그 절에 올라 있다(확인일 2026-12-19).
- **주의:** 목록만 보고 고른다. 설치 전에 각 저장소의 SKILL.md와 라이선스를 직접 확인한다. 이 저장소에는 해당 스킬을 포함하지 않았다.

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
- `skill-eval`: [anthropics/skills](https://github.com/anthropics/skills)의 스킬 구조·평가 흐름 개념을 참고해 직접 쓴 절차(원문·스크립트 복사 없음)
- `semantic-html`: harness_culwonder `skills/semantic-html/` (SKILL.md, references/*, evals)에서 복사 (MIT)
