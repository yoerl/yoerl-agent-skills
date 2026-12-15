---
name: prompt-eval
description: >-
  Guide an agent to test prompts and model outputs with promptfoo: write a
  `promptfooconfig.yaml` (prompts, providers, tests, assertions), compare prompt
  versions or models side by side, validate JSON output, use an LLM judge
  carefully, run it in CI, and read the results. Use when the user wants an
  automated check of prompt quality, a prompt A/B comparison, or a quality gate
  for an LLM app. Not for public benchmarks (eval-harness) or for testing a
  skill's behavior (skill-eval).
  Triggers: "promptfoo", "프롬프트 평가", "프롬프트 A/B", "LLM-as-a-judge", "출력 JSON 검증",
  "프롬프트 회귀 테스트".
---

# prompt-eval — promptfoo로 프롬프트·출력 평가

프롬프트와 모델 출력을 **설정 파일 하나로 반복 점검**하는 도구(promptfoo)를 쓰는 안내다. 단독으로 설치해도 동작한다.

**확인한 기준:** 공개 저장소 README·문서, 최신 릴리스 0.128.0(2026-12-13), 확인일 2026-12-14. 라이선스 MIT. 옵션·assertion 이름은 버전마다 바뀔 수 있으니 실행 전에 `promptfoo --help`와 문서로 확인한다. 출처: https://github.com/promptfoo/promptfoo (이 스킬의 문장은 직접 쓴 것이다).

## 1. 무엇을 하는 도구인가

- 프롬프트 × 모델(provider) × 테스트 입력의 **조합 전체**를 돌려 결과 표를 만든다. 프롬프트 버전 A/B, 모델 비교에 맞다.
- 결과를 **assertion**으로 자동 판정하거나, 사람이 표를 보고 판단할 수 있다(assertion은 선택).
- CI에서 품질 기준(통과율)을 못 맞추면 빌드를 실패시킬 수 있다.

## 2. 설치와 시작

```sh
npm install -g promptfoo        # 또는 brew install promptfoo / pip install promptfoo
npx promptfoo@latest init --example getting-started   # 설치 없이 예제 만들기
```

- 대부분의 provider는 API 키가 필요하다. **환경변수로만** 넣고, `.env` 파일과 키는 저장소에 올리지 않는다. 채팅·로그에 값을 적지 않는다.
- 실행: 설정 파일이 있는 폴더에서 `promptfoo eval`, 결과 보기는 `promptfoo view`(웹 화면).

## 3. 설정 파일 (`promptfooconfig.yaml`) 뼈대

```yaml
prompts:
  - 'Summarize this support ticket in one sentence: {{ticket}}'   # {{변수}} 자리
providers:
  - openai:<모델 이름>          # 사용 가능한 provider·모델 이름은 문서에서 확인
tests:
  - vars:
      ticket: 'My invoice for March shows the wrong amount.'
    assert:
      - type: icontains
        value: 'invoice'
defaultTest:                     # 모든 테스트에 공통으로 붙는 assertion
  assert:
    - type: javascript
      value: output.length < 300   # 형식·길이 같은 결정적 기준
```


- 테스트는 **핵심 사용 사례와 실패하기 쉬운 경우**를 함께 고른다.
- 프롬프트를 여러 개 적으면 버전 비교가 되고, provider를 여러 개 적으면 모델 비교가 된다. 조합이 늘수록 호출 수와 비용이 곱으로 늘어난다 — 실행 전에 규모를 알린다.
- 프롬프트·테스트를 파일로 분리(`file://...`)할 수 있다.

## 4. assertion 고르기

| 종류 | 예 | 쓰는 때 |
|------|----|---------|
| 결정적(코드로 판정) | `equals`, `contains`, `icontains`, `regex`, `is-json`(JSON 스키마 검증 가능), `contains-any/all`, `latency`, `cost`, `javascript`, `python` | 정답이 정해져 있거나 형식·길이·시간·비용을 볼 때. **먼저 이것을 쓴다** |
| 모델이 판정 | `llm-rubric`, `factuality`, `similar`(임베딩 유사도), `g-eval`, `select-best` | 의미·품질처럼 코드로 못 잴 때 |

- 어떤 종류든 앞에 `not-`을 붙이면 부정이 된다.
- 가중치와 통과 점수(threshold)를 둘 수 있다. 정확한 키 이름은 문서의 assertion 절에서 확인한다.
- **LLM 판정자(judge)는 흔들린다.** 판정 기준(rubric)을 구체적으로 쓰고, 판정 모델을 고정하고, 일부는 사람이 직접 대조한다. judge 점수만으로 배포를 결정하지 않는다.

## 5. 결과 읽기

- 표에서 실패한 칸의 **실제 출력과 실패 이유**를 먼저 읽는다. 통과율 숫자보다 이 순서가 중요하다.
- 같은 입력도 실행마다 달라질 수 있다. 중요한 판단이면 반복 실행하거나 temperature 같은 설정을 고정했는지 확인한다.
- 내보내기: `-o`로 JSON·HTML·JUnit XML 등을 지정할 수 있다(정확한 값은 `--help`).
- 실패의 원인을 **프롬프트 문제 / 테스트(assertion) 문제 / provider 일시 오류**로 나눈다. assertion이 너무 엄하거나 모호해서 틀리는 경우가 흔하다.

## 6. CI에 넣기

- 비교용 기준을 정한다(예: 전체 통과, 또는 통과율 하한). `eval` 실행에서 실패 시 비정상 종료하게 하는 옵션이 안내돼 있다(예: `--fail-on-error`, 이름은 버전 확인).
- 캐시 경로를 환경변수로 지정해 같은 호출 재실행 비용을 줄인다(`PROMPTFOO_CACHE_PATH`).
- 결과 공유 옵션(`--share`)은 결과를 외부에 올리는 기능이다. 사용자가 원할 때만 쓴다.
- 키는 CI 비밀 저장소에서 주입하고 로그에 찍히지 않게 한다.

## 7. 주의점

- 평가는 내 프롬프트와 테스트 데이터를 provider에 보낸다(도구 자체는 로컬에서 돌지만 모델 호출은 외부로 나간다). 개인정보·비밀이 든 데이터는 승인 없이 보내지 않는다.
- red teaming(취약점 스캔) 기능도 있으나 이 스킬의 범위 밖이다. 필요하면 문서의 별도 절을 본다.
- 이 스킬은 도구를 실행해 확인한 것이 아니라 공개 문서를 근거로 쓴 안내다. 설정 키가 안 맞으면 문서와 `--help`가 우선이다.

## 하지 않는 것

- 모르는 assertion·옵션 이름을 지어내기
- API 키·토큰을 출력하거나 파일에 쓰기
- judge 점수만으로 "품질이 좋아졌다"고 결론 내기
