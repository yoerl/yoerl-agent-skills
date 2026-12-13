---
name: cloudtype-cli
description: >-
  Use the Cloudtype CLI (`ctype`) safely: install, log in, switch project/stage,
  deploy with `ctype apply`, check status, read logs, attach a terminal — and avoid
  the known traps (API-key tokens cannot read logs, `ctype list` masks env values
  as `****`, env changes and prod deploys need explicit user approval).
  Use when the user asks about "ctype", "cloudtype CLI", "클라우드타입 배포",
  "ctype apply", "ctype logs", "ctype term", "클라우드타입 로그", "환경변수 배포".
---

# Cloudtype CLI (`ctype`)

Cloudtype 배포를 CLI로 다룰 때 따르는 절차와 주의점. 공식 문서 4쪽(설치·배포·로그뷰·터미널 접속, `docs.cloudtype.io/ko/developers/cli/`)과 CLI 도움말(v0.7.1에서 확인)을 바탕으로 한다. 문서에 없는 동작은 `[문서에 없음]`으로 표시한다. 이 스킬은 **다른 문서·스킬 없이 단독으로 동작**한다.

## 먼저 지킬 규칙 (안전)

| 규칙 | 내용 |
|------|------|
| 읽기 먼저 | 변경 전에 `ctype use`·`ctype list`로 **어느 스코프/프로젝트/배포환경**인지 확인하고 말한다. |
| 건별 승인 | `apply`·`update`(재배포), `remove`, 환경변수 추가·변경, `terminal`은 **사용자에게 대상·내용을 보여 주고 건별 승인**을 받은 뒤에만 실행한다. 이전 승인을 다른 건에 재사용하지 않는다. |
| 운영 | 운영(prod) 배포환경·서비스는 사용자가 **운영이라고 명시해 승인**한 뒤에만 건드린다. 테스트용 승인은 운영에 적용되지 않는다. |
| 비밀값 | API 키·토큰·비밀번호·환경변수 값은 **출력·기록·커밋하지 않는다.** 로그인은 사용자가 본인 터미널에서 입력한다(채팅에 받지 않는다). 설명이 필요하면 `<API_KEY_TOKEN>`·`<VALUE>` 같은 자리표시자를 쓴다. |
| 로그 마스킹 | 로그에는 토큰·개인정보가 찍힐 수 있다. 공유할 때는 필요한 시각·키워드 줄만 추리고 민감정보는 가린다. |

## 1. 설치·로그인·프로젝트

```sh
npm i -g @cloudtype/cli          # Node.js v12 이상(문서 기준)
ctype login                      # 아이디/비밀번호(대화형)
ctype login -t <API_KEY_TOKEN>   # API 키 토큰
ctype projects                   # 프로젝트 목록
ctype project create myproject   # 없으면 생성
ctype use                        # 현재 프로젝트·배포환경 확인
ctype use myproject:main         # 프로젝트·배포환경 전환 (생략하면 main)
ctype use :development           # 배포환경만 전환
ctype use @teamname/myproject:main   # 팀 스코프 지정
```

- 같은 로그인 방식이라도 **권한이 다르다** — 아래 [주의점 1](#주의점) 참고.
- [문서에 없음] 토큰 저장 위치, 지원 OS.

## 2. 배포 (`apply`)

`.cloudtype/app.yaml` 예(일반 예시 값):

```yaml
name: myapp
app: node@16
options:
  git:
    branch: main
    url: https://github.com/example-org/example-app.git
  env:
    - name: NODE_ENV
      value: production
  install: npm ci --production
  ports: 3000
  start: npm start
```

```sh
ctype apply                 # 인수가 없으면 .cloudtype/app.yaml
ctype apply -f myapp.yaml   # 파일 지정
ctype ls                    # 배포 확인 (list의 별칭)
ctype presets               # 플랫폼별 프리셋 목록
ctype create <프리셋> -f <파일>   # 프리셋으로 설정 파일 생성
```

배포 절차:
1. `ctype use`로 대상(프로젝트·배포환경) 확인 → 사용자에게 알린다.
2. 적용할 spec을 사용자에게 보여 주고(값은 가린 채) 승인을 받는다.
3. [주의점 2](#주의점)의 대조를 마친 뒤 `ctype apply`.
4. [주의점 3](#주의점)의 방법으로 적용 여부를 확인한다.

CLI 도움말에는 `update [이름..]`, `remove|rm [이름..]`도 있다(문서 4쪽에는 없음). 둘 다 승인 대상이다.

## 3. 로그

```sh
ctype ins                               # 컨테이너 ID 조회 (예: node:node:0)
ctype logs node node:node:0             # 실시간 로그
ctype logs node node:node:0 -l 10       # 마지막 N줄부터
ctype logs node node:node:0 -m          # 시각 함께 표시
ctype logs node node:node:0 -t @team/project:dev   # 다른 배포환경
```

CLI v0.7.1 도움말 기준 추가 옵션: `-f/--follow`(기본 true라 계속 따라간다 → 한 번만 읽으려면 `-f false`), `-p/--previous`(직전 컨테이너 로그, 재시작 원인 확인), `-s/--sinceSeconds`(최근 N초), `-l/--tailLines`(기본 250).
- 읽기 예: `ctype logs <서비스> <컨테이너ID> -f false -l 2000 -m -s 7200`
- 특정 시각 구간을 직접 지정하는 옵션은 [문서에 없음] → `-m`으로 시각을 찍어 받은 뒤 로컬에서 시각·키워드로 거른다.
- 컨테이너가 재시작·재배포되면 이전 로그는 없을 수 있다.
- **API 키 토큰으로는 로그를 못 본다** — [주의점 1](#주의점).

## 4. 터미널 접속 (attach)

```sh
ctype ins
ctype term node node:node:0                 # 컨테이너 셸 접속 (terminal의 별칭)
ctype term node node:node:0 -t @team/project:dev
```

컨테이너 안에서는 쓰기·삭제가 가능하고 환경변수·비밀값이 보일 수 있다. **건별 승인** 대상이다. API 키 토큰으로는 접속이 거부될 수 있다([주의점 1](#주의점)).

## 주의점

실제 운영 중 겪은 일이다. 앞의 절차보다 우선한다.

1. **CLI 토큰은 `list`·`deploy`만 된다.** API 키/CLI 토큰으로 로그인한 세션에서 `ctype logs`·`ctype terminal`(`whoami` 포함)은 "permission denied: … Use the console for this request."로 거부된다(공식 문서에 없는 동작). 로그·터미널이 필요하면 **콘솔을 쓰거나**, 사용자가 본인 계정으로 직접 `ctype login`(아이디·비밀번호)한 세션에서만 읽는다. 계정으로 로그인하면 저장된 세션이 그 계정의 권한으로 바뀔 수 있으므로[추측], 끝나면 `ctype logout` 후 원래 토큰으로 다시 로그인하도록 안내한다.
2. **`ctype list`는 환경변수 값을 `****`로 가려서 돌려준다.** 조회 결과를 저장해 그대로 `ctype apply`하면 `****`가 실제 값 자리에 들어가 설정이 망가질 수 있다. 그래서 "실행 중 설정을 내려받아 다시 apply"하는 방식은 쓰지 않는다. apply할 spec은 **저장소의 설정 파일**을 쓰고, 적용 전에 ① spec에 `****`가 없는지 ② 확인된 기존 설정(요약값)과 같은지 대조한다. 대조를 못 했으면 apply하지 않고 사용자에게 알린다. 운영 배포 전에도 같은 대조를 하고 승인 요청에 적는다.
3. **적용 여부는 `ctype list -o json`으로 확인한다.** 서비스 항목의 `applied`와 `deploying`을 본다. "적용됨(`applied`)"을 배포 끝으로 볼지는 사용자가 정한 기준을 따른다(이 스킬은 판단하지 않고 값을 보고한다). `deploying`이 참이면 아직 진행 중이라고 보고한다.
4. **환경변수 추가·변경은 사용자 건별 승인만.** 승인 요청에는 대상 서비스·배포환경·변수 **이름**과 바뀌는 방향을 적고 값은 쓰지 않는다. 키·토큰·비밀값은 출력·기록하지 않는다. 운영 서비스는 사용자가 명시 승인한 뒤에만 한다.

## 위험 구분

| 명령 | 성격 | 승인 |
|------|------|------|
| `list/ls`, `use`(조회), `projects`, `presets`, `ins` | 읽기 | 불필요 |
| `logs`(읽기, `-f false`) | 읽기(민감정보가 찍힐 수 있음) | 로그인 권한이 있을 때만, 요약만 공유 |
| `apply`, `update` | 쓰기: 재배포(재시작) | 건별 승인, 운영은 명시 승인 |
| `remove/rm`, 환경변수·비밀값 변경, `project create` | 삭제·설정 변경 | 건별 승인 |
| `terminal/term` | 컨테이너 진입 | 건별 승인 |

## 완료 전 점검

- [ ] 대상(스코프·프로젝트·배포환경)을 `ctype use`로 확인하고 사용자에게 알렸다
- [ ] 쓰기 작업은 건별 승인을 받았고, 운영은 명시 승인을 받았다
- [ ] apply 전에 spec에 `****`가 없고 확인된 설정과 같음을 대조했다
- [ ] 적용 여부를 `ctype list -o json`의 `applied`·`deploying`로 확인해 값 그대로 보고했다
- [ ] 출력·기록에 키·토큰·비밀번호·환경변수 값이 없다

## 하지 말 것

- 조회한 설정을 대조 없이 그대로 `apply`
- 토큰 로그인 세션에서 `logs`·`terminal`이 되길 기대하고 반복 시도(콘솔 또는 계정 로그인으로 전환)
- 비밀값·토큰을 채팅·로그·커밋에 쓰기, 로그인 자격 증명을 사용자에게서 채팅으로 받기
- 이전 승인을 다른 서비스·배포환경·운영에 재사용
- 문서에 없는 옵션을 있는 것처럼 안내(`[문서에 없음]`으로 표시)
