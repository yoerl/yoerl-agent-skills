---
name: eval-harness
description: >-
  Guide an agent to run public LLM benchmarks with EleutherAI's
  lm-evaluation-harness (`lm-eval` / `lm_eval`): install the right backend,
  pick tasks, run against a local or API model, save samples, and read results
  without overclaiming. Use when the user asks to benchmark a model on public
  tasks (hellaswag, gsm8k, ...) or compare checkpoints. Not for testing your
  own prompts or skills (use prompt-eval / skill-eval).
  Triggers: "lm-eval", "lm-evaluation-harness", "벤치마크 돌려줘", "모델 평가 하네스",
  "hellaswag", "gsm8k", "체크포인트 비교".
---

# eval-harness — lm-evaluation-harness 사용 안내

공개 벤치마크(60개 이상의 표준 과제)로 언어 모델을 같은 조건에서 재는 도구다. 로컬 모델(transformers, vLLM 등)과 API 모델을 다룬다. 이 스킬은 **도구를 올바르게 쓰는 순서와 주의점**을 안내하며, 단독으로 설치해도 동작한다.

**확인한 기준:** 공개 저장소 README, 최신 릴리스 v0.4.13(2026-08-31), 확인일 2026-12-14. 라이선스 MIT. 옵션·과제 이름은 버전마다 바뀔 수 있으니 실행 전에 `lm-eval -h`·`lm-eval run -h`로 확인한다. 출처: https://github.com/EleutherAI/lm-evaluation-harness (이 스킬의 문장은 직접 쓴 것이다).

## 언제 쓰나 / 쓰지 않나

| 쓴다 | 쓰지 않는다 |
|------|-------------|
| 공개 벤치마크 점수로 모델·체크포인트를 비교 | 내 프롬프트의 출력 품질 점검 → `prompt-eval` |
| 같은 과제·설정으로 재현 가능한 숫자가 필요 | 내 스킬이 맞게 동작하는지 점검 → `skill-eval` |

## 1. 시작 전 확인 (사용자에게 한 번에)

1. 어떤 모델인가: 로컬 가중치(경로·허브 이름)인가, API 서버인가.
2. 어떤 과제인가: 목록은 `lm-eval ls tasks`로 본다. 모르면 과제 이름을 추측하지 않는다.
3. 자원: GPU 유무, 디스크(모델 내려받기), 예상 시간. 큰 실행은 시작 전에 알린다.
4. 비밀값: API 키·허브 토큰은 환경변수로만 쓰고 출력·기록하지 않는다.

## 2. 설치

- 기본 패키지: 저장소를 받아 `pip install -e .`.
- **모델 백엔드는 따로 설치한다**(기본 패키지에 `transformers`·`torch`가 들어 있지 않다고 안내돼 있다). 예: `pip install "lm_eval[hf]"`, `"lm_eval[vllm]"`, `"lm_eval[api]"`. 여러 개는 `"lm_eval[hf,vllm,api]"`.

## 3. 실행

로컬 모델(transformers 백엔드) 예:

```sh
lm_eval --model hf \
  --model_args pretrained=EleutherAI/pythia-160m \
  --tasks lambada_openai,hellaswag \
  --batch_size 8
```

- 모델 생성자 인자는 `--model_args key=value,...`로 넘긴다(예: `revision`, `dtype`, 로컬 경로).
- `--batch_size auto`로 자동 크기 탐지도 된다.
- API·로컬 서버(OpenAI 호환) 예: `--model local-completions --tasks gsm8k --model_args model=<이름>,base_url=http://<주소>/v1/completions,num_concurrent=1,max_retries=3,tokenized_requests=False,batch_size=16`. 서버 종류별 지원 여부는 저장소의 API 안내 문서로 확인한다.
- 그 밖: `--num_fewshot N`, `--limit N`(표본 수 제한), `--output_path <폴더>`, `--log_samples`(응답 기록), `--use_cache <폴더>`(이어 돌리기), `--predict_only`(채점 없이 생성만), `--check_integrity`(과제 데이터 점검).

**먼저 작게:** 처음에는 `--limit 10` 같은 작은 실행으로 답 추출과 채점이 맞게 되는지 샘플을 눈으로 본다. 닫힌 채팅 API에서는 특히 필요하다고 안내돼 있다. 작은 표본의 점수는 동작 확인용이지 성능 수치로 보고하지 않는다.

## 4. 결과 읽기

- 과제마다 지표와 표준오차가 표로 나온다. 결과 파일의 키 이름·구조는 이 스킬에서 확인하지 못했다 `[문서에 없음]`. 실제 출력 파일을 열어 확인한다.
- 비교는 **같은 과제 버전·같은 few-shot 수·같은 설정**끼리만 한다. 다른 설정의 숫자를 나란히 놓지 않는다.
- 보고에 반드시 적는 것: 도구 버전, 모델 식별(경로·리비전), 과제와 few-shot 수, `--limit` 사용 여부, 실행 날짜.
- 표준오차보다 작은 차이를 우열로 말하지 않는다.
- 리더보드 점수와 같다고 단정하지 않는다(설정이 같다는 근거가 있을 때만).

## 5. 주의점

- `--model_args trust_remote_code=True`는 원격 코드를 실행한다. 사용자 승인 없이 켜지 않는다.
- 코드를 실행하는 과제는 위험하다. 필요하면 `--predict_only`로 생성만 얻고 채점은 격리된 환경에서 한다.
- 결과·샘플을 허브에 올리는 옵션(`--hf_hub_log_args`)은 외부 게시다. 사용자가 시킨 때만 쓰고, 비공개 저장소 설정을 확인한다.
- 모델 내려받기·장시간 실행·API 호출은 비용이 든다. 시작 전에 규모를 알린다.
- 이 스킬은 도구를 실제로 실행해 확인한 것이 아니라 공개 문서를 근거로 쓴 안내다. 옵션이 안 맞으면 `-h` 출력이 우선이다.

## 하지 않는 것

- 모르는 과제 이름·옵션을 지어내기, 점수를 지어내거나 기억으로 인용하기
- 승인 없이 대용량 내려받기·원격 코드 실행·외부 게시
