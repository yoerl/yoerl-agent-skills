# 브라우저로 돌리기

`webapp-testing` 스킬의 방법(화면을 먼저 보고 → 누를 것을 찾고 → 한다)으로 돌린다. 브라우저는 **에고가 기본**이고, 에고를 못 쓰면 **묻지 않고** 다음 브라우저로 넘어간다. 로그인하지 않은 상태를 보는 케이스는 빈 브라우저(아래 3)로 한다.

## 1. 준비 (실행마다 한 번)

1. **`webapp-testing` 읽기:** 프로젝트나 홈의 `.claude/skills/`·`.agents/skills/`에서 `webapp-testing/SKILL.md`를 찾아 읽는다. 없으면 `npx skills add anthropics/skills@webapp-testing -y`로 설치하고 보고에 한 줄 적는다.
2. **브라우저 고르기:** 위에서부터 되는 것을 쓴다.

| 순서 | 브라우저 | 되는지 보는 법 | 돌리는 법 |
|---|---|---|---|
| 1 (기본) | 에고 | `ego-browser nodejs -e 'console.log("ego-browser ready")'`가 30초 안에 `ego-browser ready`를 보인다 | 아래 2 |
| 2 | Chrome | 아래 3의 스크립트가 열어 본다 | 아래 3 |
| 3 | 그 컴퓨터의 **기본 브라우저** | 아래 「기본 브라우저 알아내기」 | 아래 3 |

**기본 브라우저 알아내기**

| 운영체제 | 명령 |
|---|---|
| macOS | `defaults read ~/Library/Preferences/com.apple.LaunchServices/com.apple.launchservices.secure LSHandlers`에서 `LSHandlerURLScheme = https`가 있는 묶음의 `LSHandlerRoleAll`(없으면 Safari) |
| Windows | `reg query "HKCU\\Software\\Microsoft\\Windows\\Shell\\Associations\\UrlAssociations\\https\\UserChoice" /v ProgId` |
| Linux | `xdg-settings get default-web-browser` |

| 기본 브라우저 | 아래 3의 `DEFAULT` 값 |
|---|---|
| Edge | `{"channel": "msedge"}` |
| Brave 등 Chromium 계열 | `{"executable_path": "그 브라우저 실행 파일"}` |
| Safari | `"webkit"` (Safari와 같은 엔진이며 Safari 앱은 아니다. 결과에 그렇게 적는다) |
| Firefox | `"firefox"` (Playwright용 Firefox. 결과에 그렇게 적는다) |
| 에고·Chrome(이미 실패한 것) 또는 알 수 없음 | `None` |

- 기본 브라우저도 못 쓰면(이미 실패한 것이거나 열리지 않으면) 마지막으로 **Playwright에 든 Chromium**을 쓴다.
- `webkit`·`firefox`처럼 내려받지 않은 것이 필요하면 `playwright install`로 내려받아도 되는지 한 번 묻는다.
- 사용자가 브라우저를 정했으면 그것을 쓴다.
- **로그인하지 않은 상태를 보는 케이스**(사전 조건이 비로그인·로그아웃)는 에고를 쓰지 않고 3의 스크립트로 한다(Chrome부터). `new_context()`는 늘 빈 상태라 사용자의 로그인을 풀지 않아도 된다.
- 실행 중에 에고가 멈추거나 꺼지면 그 케이스를 **처음부터** 다음 브라우저로 다시 한다. 이미 끝난 케이스는 그대로 둔다.
- 사용자가 에고 화면을 직접 잡으면 넘어가지 않고 멈춘 뒤 묻는다.
- 쓴 브라우저를 결과 문서 머리의 `브라우저`에 적는다. 에고가 아니면 이유도 적는다.
- 모두 안 되면 `playwright install chromium`으로 내려받아도 되는지 한 번 묻는다.
- `webapp-testing`의 `scripts/with_server.py`는 설계 문서에 `로컬 실행` 줄이 있고 서버가 떠 있지 않을 때만 쓴다. 배포된 시험 주소에는 쓰지 않는다.
- 캡처는 `webapp-testing` 예시의 `/tmp`가 아니라 이미지 폴더(SKILL.md 「결과 파일」)에 둔다.

## 2. 에고로 돌리기 (기본)

에고는 Playwright가 아니다. **`webapp-testing`의 Python 스크립트는 에고에서 돌지 않으므로** 순서만 따르고 명령은 에고 것을 쓴다. 시작 전에 `ego-browser skill`이 보여 주는 안내를 읽는다.

**케이스 하나 · 폭 하나 = 스크립트 하나.** 스크립트마다 새 탭을 열고 끝나면 닫는다.

```js
// 실행: ego-browser nodejs < 이 파일
const SPACE = "TS-EXAMPLE-001 1223-1530";          // 이번 실행 전체에서 이름 하나만 쓴다(TS ID + 시각)
const START = "https://test.example.com/start";    // 설계 문서 1번 단계의 전체 주소
const OUT = "/절대/경로/이미지폴더";
const CASE = "TC-801", WIDTH = 1440, WAIT = 10_000; // WAIT = 설계 문서의 기본 기다림
// 캡처에서 가릴 것(아래 「증거 캡처」). 이메일·전화번호는 적지 않아도 가려진다
const COVER = [];  // 가릴 자리의 CSS 선택자 (예: 화면 위의 계정 이름 칸)
const HIDE = [];   // 가릴 글자 (예: 목록에 나오는 사람 이름)
const KEEP = [];   // 판정에 쓰는 시험용 전화번호·이메일. 가리지 않는다

const spaces = await listTaskSpaces();
const task = spaces.some((s) => s.name === SPACE) ? await useTaskSpace(SPACE) : await createTaskSpace(SPACE);
const page = await task.newPage();

// 화면 폭: 스크립트마다 다시 맞추고 실제 폭을 읽어 확인한다
const setWidth = async (width) => {
  await page.cdp("Emulation.setDeviceMetricsOverride", { width, height: 900, deviceScaleFactor: 1, mobile: false });
  await page.waitForFunction((w) => window.innerWidth === w, width, { timeout: 5_000 });
};
// 보여야 할 것: 화면에 보이는 글자만 읽는다 (아래 「문구 확인」)
const FIND = ([text, item, rows, contains, absent]) => {
  const norm = (s) => (s ?? "").replace(/\s+/g, " ").trim();
  const shown = (el) => el.checkVisibility({ visibilityProperty: true });
  const scopes = item
    ? [...document.querySelectorAll(rows)].filter((r) => shown(r) && norm(r.innerText).includes(item))
    : [document.body];
  const found = scopes.some((s) => contains
    ? norm(s.innerText).includes(text)
    : [s, ...s.querySelectorAll("*")].some((el) => shown(el) && norm(el.innerText) === text));
  return absent ? !found : found;
};
const ROWS = "tr, li, article, [role=row], [role=listitem]"; // 화면을 보고 줄·카드 선택자를 맞춘다
let step = 0, place = [];                              // place = 멈췄을 때 찍기 전에 보여 줄 자리
const at = (number) => { step = number; place = []; }; // 단계를 넘길 때마다 부른다
const check = (text, { item = "", near = "", rows = ROWS, contains = false, absent = false } = {}) => {
  place = [item, near, text].filter(Boolean);          // near = 그 화면·목록의 제목
  return page.waitForFunction(FIND, [text, item, rows, contains, absent], { timeout: WAIT });
};
const see = (text, options) => check(text, options);
// 없어야 할 것: 먼저 화면이 다 나온 표시(after)를 기다리고, 잠시 뒤에도 없는지 본다
const gone = async (text, after, options = {}) => {
  await check(after, { contains: true });
  const missing = { ...options, near: after, contains: true, absent: true };
  await check(text, missing);
  await page.waitForTimeout(1_500);
  await check(text, missing);
};
// 증거 캡처 전에: 확인하는 글자·항목이 화면 안에 보이게 옮긴다 (캡처는 보이는 부분만 찍힌다)
const REVEAL = (text) => {
  const norm = (s) => (s ?? "").replace(/\s+/g, " ").trim();
  const el = [...document.body.querySelectorAll("*")].filter((e) => e.checkVisibility({ visibilityProperty: true }) && norm(e.innerText).includes(text)).pop();
  el?.scrollIntoView({ block: "center" });
  return Boolean(el);
};
const reveal = (text) => page.evaluate(REVEAL, text);
// 캡처 전에 개인정보를 검은 칸으로 덮는다 (찍은 뒤 지운다)
const MASK = ([hide, keep, cover]) => {
  const auto = [/[\w.+-]+@[\w-]+(\.[\w-]+)+/g, /(?<!\d)0\d{1,2}[-. ]?\d{3,4}[-. ]?\d{4}(?!\d)/g]; // 이메일, 전화번호
  const spans = (s) => {
    const found = auto.flatMap((re) => [...s.matchAll(re)].filter((m) => !keep.includes(m[0])).map((m) => [m.index, m[0].length]));
    for (const word of hide.filter(Boolean))
      for (let i = s.indexOf(word); i >= 0; i = s.indexOf(word, i + word.length)) found.push([i, word.length]);
    return found;
  };
  const box = ({ left, top, width, height }) => {
    if (!width || !height) return;
    const mask = document.createElement("x-mask");
    mask.className = "__mask";
    mask.style.cssText = `display:block;position:fixed;left:${left}px;top:${top}px;width:${width}px;height:${height}px;background:#000;z-index:2147483647;pointer-events:none`;
    document.documentElement.append(mask);
  };
  const shown = (el) => el?.checkVisibility({ visibilityProperty: true, opacityProperty: true });
  const texts = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let node = texts.nextNode(); node; node = texts.nextNode()) {
    if (!shown(node.parentElement)) continue;
    for (const [start, length] of spans(node.data)) {
      const range = document.createRange();
      range.setStart(node, start);
      range.setEnd(node, start + length);
      [...range.getClientRects()].forEach(box);
    }
  }
  for (const el of document.querySelectorAll("input, textarea"))
    if (shown(el) && spans(el.value).length) box(el.getBoundingClientRect());
  for (const selector of cover) document.querySelectorAll(selector).forEach((el) => box(el.getBoundingClientRect()));
};
// 캡처: 아주 작은 점을 움직여 화면이 멈춰 있어도 찍히게 한다
const shot = async (name) => {
  await page.evaluate(MASK, [HIDE, KEEP, COVER]);
  await page.evaluate(() => {
    const dot = document.createElement("i");
    dot.id = "__shot_dot";
    dot.style.cssText = "position:fixed;right:0;bottom:0;width:1px;height:1px;background:#fff;pointer-events:none";
    document.documentElement.append(dot);
    dot.animate([{ opacity: 0.99 }, { opacity: 1 }], { duration: 200, iterations: Infinity });
  });
  try { return await page.screenshot({ path: `${OUT}/${CASE}-${WIDTH}-${name}.png` }); }
  finally { await page.evaluate(() => document.querySelectorAll("#__shot_dot, .__mask").forEach((el) => el.remove())); }
};

try {
  await setWidth(WIDTH);
  at(1); await page.goto(START);
  at(2); await page.fill("loc=role:textbox[name='이름']", "시험");
  at(3); await page.click("loc=role:button[name='저장']"); await see("저장되었습니다.", { contains: true }); await reveal("저장되었습니다."); await shot("3");
  console.log(`${CASE} ${WIDTH}: 모든 단계 맞음`);
} catch (error) {
  console.log(`${CASE} ${WIDTH}: ${step}번에서 멈춤 - ${String(error.message).slice(0, 200)}`);
  for (const where of place) if (await reveal(where).catch(() => false)) break; // 실패한 자리를 화면 안으로
  await shot(`${step}-멈춤`);
} finally {
  await page.close();
}
```

모든 케이스가 끝나면 에고 작업을 닫는다(사용자의 탭은 닫지 않는다).

```bash
ego-browser nodejs -e 'const t = await useTaskSpace("TS-EXAMPLE-001 1223-1530"); await t.finish({ keep: [] });'
```

### 에고에서 틀리기 쉬운 것 (에고 0.6.5.39에서 확인, 2026-12-23)

| 하면 안 되는 것 | 생기는 일 | 대신 |
|---|---|---|
| `text=문구`로 '보여야 할 것'을 판정 | 화면에 없어도 페이지 코드 안의 같은 글자를 찾아 "있다"고 답한다. **실패가 통과가 된다** | 위 `see()` |
| 멈춘 화면을 `page.screenshot()`으로 바로 찍기 | 15초 멈추고, 그 뒤 누르는 위치가 틀어지는데도 "눌렀다"고 답한다 | 위 `shot()` |
| 앞 스크립트에서 맞춘 폭을 믿기 | 폭이 달라진 채 시험할 수 있다 | 스크립트마다 `setWidth()` |

- "눌렀다"는 답은 통과 근거가 아니다. 누른 뒤 `보여야 할 것`이 화면에 보여야 한다.
- 캡처가 멈춘 탭은 더 쓰지 않는다. 닫고 새 탭에서 그 케이스를 처음부터 한다.

### 에고는 평소 쓰는 로그인 상태를 함께 쓴다

- 설계 문서에 적힌 **시험 주소만** 연다. 다른 사이트와 사용자의 탭은 보거나 닫지 않는다.
- 쿠키·저장 값을 **전체로 지우는 명령을 쓰지 않는다**(`Network.clearBrowserCookies`, `Network.clearBrowserCache`, `Storage.clearCookies`). 사용자의 모든 사이트 로그인이 풀리고 되돌릴 수 없다.
- 사용자가 시험용 에고 프로필을 정했으면 `profiles()`에서 찾아 `createTaskSpace(이름, { profileId })`로 연다.

## 3. 다른 브라우저로 돌리기 (에고를 못 쓸 때)

`webapp-testing`의 Playwright 스크립트를 쓴다. 이미 떠 있는 브라우저에 붙지 않고 매번 빈 상태로 새로 연다(직접 받은 로그인은 저장해 두고 넣는다, 5).

```python
from playwright.sync_api import sync_playwright

START = "https://test.example.com/start"   # 설계 문서 1번 단계의 전체 주소
OUT = "/절대/경로/이미지폴더"
CASE, WIDTH, WAIT = "TC-801", 1440, 10_000  # WAIT = 설계 문서의 기본 기다림
# 캡처에서 가릴 것(아래 「증거 캡처」). 이메일·전화번호는 적지 않아도 가려진다
COVER = []  # 가릴 자리의 CSS 선택자
HIDE = []   # 가릴 글자
KEEP = []   # 판정에 쓰는 시험용 전화번호·이메일. 가리지 않는다

DEFAULT = None  # 기본 브라우저 값(위 표). Chrome이 안 될 때만 쓴다

FIND = r"""([text, item, rows, contains, absent]) => {
  const norm = (s) => (s ?? "").replace(/\s+/g, " ").trim();
  const shown = (el) => el.checkVisibility({ visibilityProperty: true });
  const scopes = item
    ? [...document.querySelectorAll(rows)].filter((r) => shown(r) && norm(r.innerText).includes(item))
    : [document.body];
  const found = scopes.some((s) => contains
    ? norm(s.innerText).includes(text)
    : [s, ...s.querySelectorAll("*")].some((el) => shown(el) && norm(el.innerText) === text));
  return absent ? !found : found;
}"""
ROWS = "tr, li, article, [role=row], [role=listitem]"  # 화면을 보고 줄·카드 선택자를 맞춘다

step, place = 0, []  # place = 멈췄을 때 찍기 전에 보여 줄 자리

def at(number):  # 단계를 넘길 때마다 부른다
    global step
    step = number
    place.clear()

def see(page, text, item="", rows=ROWS, contains=False, absent=False, near=""):
    place[:] = [w for w in (item, near, text) if w]  # near = 그 화면·목록의 제목
    page.wait_for_function(FIND, arg=[text, item, rows, contains, absent], timeout=WAIT)

REVEAL = r"""(text) => {
  const norm = (s) => (s ?? "").replace(/\s+/g, " ").trim();
  const el = [...document.body.querySelectorAll("*")].filter((e) => e.checkVisibility({ visibilityProperty: true }) && norm(e.innerText).includes(text)).pop();
  el?.scrollIntoView({ block: "center" });
  return Boolean(el);
}"""

def reveal(page, text):  # 증거 캡처 전에 확인하는 글자·항목을 화면 안으로 옮긴다
    return page.evaluate(REVEAL, text)

def gone(page, text, after, item="", rows=ROWS):
    see(page, after, contains=True)
    see(page, text, item, rows, contains=True, absent=True, near=after)
    page.wait_for_timeout(1_500)
    see(page, text, item, rows, contains=True, absent=True, near=after)

MASK = r"""([hide, keep, cover]) => {
  const auto = [/[\w.+-]+@[\w-]+(\.[\w-]+)+/g, /(?<!\d)0\d{1,2}[-. ]?\d{3,4}[-. ]?\d{4}(?!\d)/g]; // 이메일, 전화번호
  const spans = (s) => {
    const found = auto.flatMap((re) => [...s.matchAll(re)].filter((m) => !keep.includes(m[0])).map((m) => [m.index, m[0].length]));
    for (const word of hide.filter(Boolean))
      for (let i = s.indexOf(word); i >= 0; i = s.indexOf(word, i + word.length)) found.push([i, word.length]);
    return found;
  };
  const box = ({ left, top, width, height }) => {
    if (!width || !height) return;
    const mask = document.createElement("x-mask");
    mask.className = "__mask";
    mask.style.cssText = `display:block;position:fixed;left:${left}px;top:${top}px;width:${width}px;height:${height}px;background:#000;z-index:2147483647;pointer-events:none`;
    document.documentElement.append(mask);
  };
  const shown = (el) => el?.checkVisibility({ visibilityProperty: true, opacityProperty: true });
  const texts = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let node = texts.nextNode(); node; node = texts.nextNode()) {
    if (!shown(node.parentElement)) continue;
    for (const [start, length] of spans(node.data)) {
      const range = document.createRange();
      range.setStart(node, start);
      range.setEnd(node, start + length);
      [...range.getClientRects()].forEach(box);
    }
  }
  for (const el of document.querySelectorAll("input, textarea"))
    if (shown(el) && spans(el.value).length) box(el.getBoundingClientRect());
  for (const selector of cover) document.querySelectorAll(selector).forEach((el) => box(el.getBoundingClientRect()));
}"""

def shot(page, name):  # 개인정보를 덮고 찍은 뒤 덮은 칸을 지운다
    page.evaluate(MASK, [HIDE, KEEP, COVER])
    try:
        page.screenshot(path=f"{OUT}/{CASE}-{WIDTH}-{name}.png")
    finally:
        page.evaluate("() => document.querySelectorAll('.__mask').forEach((el) => el.remove())")

def open_browser(p, headless=True):
    tries = [("chrome", p.chromium, {"channel": "chrome"})]
    if DEFAULT in ("webkit", "firefox"):
        tries.append((f"기본 브라우저({DEFAULT})", getattr(p, DEFAULT), {}))
    elif DEFAULT:
        tries.append(("기본 브라우저", p.chromium, DEFAULT))
    tries.append(("Playwright Chromium", p.chromium, {}))
    for name, kind, options in tries:
        try:
            return kind.launch(headless=headless, **options), name
        except Exception as error:
            print(f"{name} 못 씀: {str(error).splitlines()[0][:120]}")
    raise SystemExit("쓸 수 있는 브라우저가 없다")

with sync_playwright() as p:
    browser, name = open_browser(p)
    page = browser.new_context(viewport={"width": WIDTH, "height": 900}).new_page()
    page.set_default_timeout(WAIT)
    try:
        at(1); page.goto(START)
        at(2); page.get_by_role("textbox", name="이름").fill("시험")
        at(3); page.get_by_role("button", name="저장").click()
        see(page, "저장되었습니다.", contains=True)
        reveal(page, "저장되었습니다.")
        shot(page, "3")
        print(f"{CASE} {WIDTH}: 모든 단계 맞음 ({name} {browser.version})")
    except Exception as error:
        print(f"{CASE} {WIDTH}: {step}번에서 멈춤 - {str(error).splitlines()[0][:200]}")
        for where in place:  # 실패한 자리를 화면 안으로 옮긴 뒤 찍는다
            if reveal(page, where):
                break
        shot(page, f"{step}-멈춤")
    finally:
        browser.close()
```

**실행 명령** (위에서부터 되는 것. 프로젝트에는 아무것도 설치하지 않는다)

1. `python3 -c "import playwright"`가 되면 `python3 이파일.py`
2. `uv`가 있으면 `uv run --no-project --with playwright python 이파일.py` (처음 한 번 약 50MB를 임시 공간에 내려받는다)
3. 둘 다 없으면 프로젝트 밖 임시 폴더에 `python3 -m venv`로 만들어 그 안에서 `pip install playwright` 뒤 실행한다

## 4. 설계 문서의 말을 브라우저에서 하는 법

| 설계 문서 | 에고 | 다른 브라우저 |
|---|---|---|
| 새 시크릿 창에서 연다 | 시크릿 창이 없다. 로그인하려고 여는 것이면, 같은 계정의 로그인이 남아 있을 때 그대로 쓴다. 비로그인 상태가 필요하면 에고를 쓰지 않는다(1) | `new_context()`마다 빈 상태다. 직접 받은 로그인은 저장한 것을 넣어 연다(5) |
| 계정 바꾸기 | 자리 하나에는 한 계정이다. 시험 로그인 화면·계정 파일 계정은 다시 로그인한다. 직접 로그인 계정이 둘 이상이면 계정별 자리를 쓴다(5) | 계정마다 `new_context()` |
| `.test-accounts.json` 값으로 로그인 | 스크립트 안에서 파일을 읽어 칸에 넣는다. 값을 출력하지 않고, 값이 보이는 화면은 찍지 않는다 | 〃 |
| 사용자가 직접 로그인 | `await task.handOff()` 뒤 요청한다. 끝났다고 하면 `takeOverTaskSpace(이름)`로 잇고, 로그인됐는지 화면으로 확인한다 | 창을 띄워 로그인을 받고 저장해 둔다(5) |
| 파일을 올린다 | `page.setInputFiles(선택자, 절대 경로)` | `set_input_files()` |
| 짧게 보였다 사라지는 안내 | 누르기와 `see()`를 한 스크립트에서 바로 잇는다 | 누르기 바로 다음 줄에서 확인한다 |
| 브라우저 기본 확인 창 | `page.acceptDialog()` / `page.dismissDialog()` | 누르기 전에 `page.on("dialog", …)` |
| 새 창·탭 | 누르기 전에 `page.waitForEvent("popup")` | `page.expect_popup()` |

### 문구 확인 (두 브라우저 같은 방식)

| 설계 문서의 `보여야 할 것` | 쓰는 것 | 예 |
|---|---|---|
| 문구 (기본: 보이는 그대로 같음) | `see(문구)` | `see("저장 완료")` |
| `(포함)`, 긴 안내의 일부 | `contains` | `see("저장되었습니다.", { contains: true })` |
| **어느 항목의 상태·값** (카드, 목록의 줄) | `item`에 그 항목 이름 | `see("심사 대기", { item: "시험업체-1223" })` |
| 없다 · 사라진다 | `gone(문구, 화면이 다 나온 표시)` | `gone("시험업체-1223", "심사 대기 중인 업체")` |
| 버튼이 눌리는 상태 | 버튼의 `disabled`가 아닌지 읽는다 (Playwright: `expect(…).to_be_enabled()`) | |

- **상태 문구는 반드시 `item`으로 좁힌다.** '승인'·'반려'·'심사 대기'는 탭·메뉴에도 늘 있어, 화면 전체에서 찾으면 실패가 통과가 된다.
- `item`으로 멈췄으면 그 이름의 줄·카드가 `rows` 선택자에 잡히는지 먼저 본다. 안 잡히면 화면을 보고 `rows`를 고친다(도구 문제이며 실패가 아니다).
- `gone`의 '화면이 다 나온 표시'는 그 목록·화면이 다 불려야 보이는 것으로 고른다.
- 화면 안의 다른 틀(iframe)은 `see`가 읽지 못한다. 그 틀의 snapshot(에고)이나 `frame_locator()`(Playwright)로 다룬다.
- `networkidle`은 기다리지 않는다. `보여야 할 것`을 기다린다.

### 증거 캡처 (두 브라우저 같은 방식)

- 순서는 `see()`(맞는지 확인) → `reveal()`(화면 안으로) → `shot()`(캡처)이다. 항목이 있으면 `reveal(항목 이름)`으로 그 줄·카드를 보이게 한다.
- 파일 이름은 `{TC ID}-{폭}-{단계}.png`(멈춘 것은 끝에 `-멈춤`). 값이 바뀌는 케이스는 바꾸기 전 단계에서도 찍는다.
- '없다'를 확인한 것은 그것이 있었을 자리(목록·제목)를 `reveal()`한 뒤 찍는다.
- 잠깐 떴다 사라지는 안내는 `see()` 바로 다음에 찍는다.

**실패한 자리를 찍는다.** 긴 목록에서 그냥 찍으면 실패한 줄이 화면 밖에 있다. 틀은 멈추면 마지막으로 확인하던 항목(없으면 `near`의 제목, 그다음 확인하던 글자)을 화면 안으로 옮긴 뒤 찍는다. 그래서 단계는 `at(번호)`로 넘기고, 보여야 할 글자가 아예 안 뜰 수 있는 확인에는 `near`에 그 화면·목록의 제목을 준다(`see("심사 대기", { item: "시험업체-1223", near: "심사 대기 중인 업체" })`).

**개인정보는 찍기 전에 가린다.** `shot()`이 화면의 이메일·전화번호를 검은 칸으로 덮고 찍은 뒤 지운다.

- 사람 이름·주소처럼 자동으로 못 찾는 것은 먼저 화면을 보고 `COVER`(그 자리의 선택자)나 `HIDE`(글자)에 넣는다.
- 판정에 쓰는 시험용 전화번호·이메일은 `KEEP`에 화면에 보이는 모양 그대로 넣는다. 넣지 않으면 증거까지 가려진다.
- 다른 틀(iframe), 그림 속 글자, 여러 조각으로 나뉘어 그려진 번호는 가려지지 않는다.

찍은 그림은 **열어서** 확인하는 글자나 실패한 자리가 보이는지, 가려야 할 것이 남지 않았는지 본다. 남았으면 선택자를 더해 다시 찍고, 가릴 수 없으면 그 그림은 넣지 않고 `캡처 없음: 개인정보`라고 적는다.

## 5. 계정별 로그인 자리 (직접 로그인할 계정이 둘 이상일 때)

계정마다 한 번만 로그인받으려면 로그인이 서로 덮어쓰지 않아야 한다. 케이스를 시작하기 전에 모든 계정의 로그인을 받아 둔다.

### 에고: 계정마다 프로필

```js
console.log(JSON.stringify(await profiles()));   // 있는 프로필과 이름
```

- 계정마다 프로필 하나를 쓴다. 모자라면 사용자에게 에고에서 만들어 달라고 한다(이름 예: `test-member`, `test-admin`).
- 작업 공간도 계정마다 만든다: `createTaskSpace(`${SPACE} admin`, { profileId })`. `profileId`는 만들 때만 적용된다.
- 처음 한 번, 프로필끼리 로그인이 분리되는지 확인한다(시험 주소에 2분짜리 표시 값을 넣고 다른 프로필에서 안 보이는지 본다).

```js
const START = "https://test.example.com/start";
const open = async (name, profileId) => {
  const t = await createTaskSpace(name, { profileId });
  const page = await t.newPage();
  await page.goto(START);
  return { t, page };
};
const a = await open("probe A", "프로필 A의 id"), b = await open("probe B", "프로필 B의 id");
await a.page.evaluate(() => { document.cookie = "testrun_probe=1; path=/; max-age=120"; });
console.log("분리됨:", !(await b.page.evaluate(() => document.cookie.includes("testrun_probe=1"))));
await a.page.evaluate(() => { document.cookie = "testrun_probe=; path=/; max-age=0"; });
await a.t.finish({ keep: [] });
await b.t.finish({ keep: [] });
```

- 분리되지 않거나 프로필을 만들 수 없으면 아래 Chrome 방식으로 한다.

### Chrome: 로그인을 저장해 두고 다시 쓰기

```python
import shutil, tempfile
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

ORIGIN, LOGIN_URL = "https://test.example.com", "https://test.example.com/login"
STATE_DIR = tempfile.mkdtemp(prefix="testrun-login-")  # 프로젝트 밖. 한 번 만들고 케이스 스크립트에 같은 경로를 쓴다

# 로그인 받기: 계정마다 한 번, 창을 띄운다 (오래 기다리므로 백그라운드로 돌린다)
with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto(LOGIN_URL)
    page.wait_for_url(lambda u: u.startswith(ORIGIN) and not urlparse(u).path.startswith("/login"), timeout=600_000)
    context.storage_state(path=f"{STATE_DIR}/admin.json")
    browser.close()

# 케이스 스크립트: context = browser.new_context(storage_state=f"{STATE_DIR}/admin.json", viewport=...)
# 실행이 모두 끝나면: shutil.rmtree(STATE_DIR)
```

- 저장한 파일은 로그인 값과 같다. 프로젝트 안에 두지 않고, 내용을 출력하지 않고, 실행이 끝나면 폴더를 지운다.
- 로그인 뒤 주소는 **경로**로 본다. 주소 전체에서 `/login`을 찾으면 `https://login.…` 같은 주소에서 끝없이 기다린다. 기다린 뒤 로그인해야만 보이는 것도 확인한다.
- 로그인을 `sessionStorage`에 두는 사이트는 저장되지 않는다. 그때는 로그인과 그 계정의 케이스를 한 스크립트에서 한다.
- 자동화로 연 브라우저에서 소셜 로그인이 거절될 수 있다. 그러면 다른 로그인 방법을 쓰게 하거나 에고 프로필로 돌아간다.
