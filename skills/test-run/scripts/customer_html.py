#!/usr/bin/env python3
"""테스트 결과 문서(md)를 점검하고, 그림까지 담은 고객용 HTML 1개를 만든다.

쓰는 법 (markdown-it-py가 필요하다)
  python customer_html.py 결과.md                    -> 결과.html
  python customer_html.py 요약.md 결과1.md 결과2.md   -> 요약.html (한 파일에 모두 담는다)

- 「작업자 기록」 절은 넣지 않는다.
- '고칠 것'이 있으면 HTML을 만들지 않고 알린다(끝 코드 1).
- 인터넷에 접속하지 않는다. 결과 문서 폴더 밖의 파일은 담지 않는다.
"""
import base64
import re
import sys
from html import escape
from pathlib import Path
from urllib.parse import unquote

from markdown_it import MarkdownIt

WORKER_SECTION = "작업자 기록"
RESULTS = ("확인 못 함", "실패", "통과")
NO_IMAGE = "캡처 없음"
IMAGE_TYPES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}
WEB_ADDRESS = re.compile(r"[a-z][a-z0-9+.-]*:", re.I)
LEAKS = {
    "주소": re.compile(r"https?://|localhost:\d+"),
    "이메일": re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),
    "전화번호": re.compile(r"(?<!\d)0\d{1,2}[-. ]\d{3,4}[-. ]\d{4}(?!\d)"),
}
BADGE = {"됨": "ok", "안 됨": "no", "아직 모름": "wait"}
BIG_MB = 20

# 화면에서 읽어 적은 글자에 태그가 섞여 있어도 글자로만 보이게 html은 끈다
MD = MarkdownIt("commonmark", {"html": False}).enable("table")

STYLE = """
body{margin:0;background:#f3f5f7;color:#1f2328;font:16px/1.6 -apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",sans-serif;word-break:keep-all;overflow-wrap:anywhere}
article{box-sizing:border-box;max-width:960px;margin:24px auto;padding:32px 40px;background:#fff;border:1px solid #d8dee4;border-radius:12px}
h1{margin:0 0 .5em;font-size:1.6em;line-height:1.35}
h1 span{display:inline-block;padding:0 .45em;border-radius:.3em}
.ok{background:#dafbe1;color:#116329}.no{background:#ffebe9;color:#a40e26}.wait{background:#e7ebef;color:#424a53}
h2{margin:1.8em 0 .6em;padding-bottom:.3em;border-bottom:1px solid #d8dee4;font-size:1.25em}
h3{margin:1.8em 0 .2em;font-size:.9em;color:#59636e}
p,ul,ol{margin:0 0 .9em}ul,ol{padding-left:1.4em}
table{display:block;overflow-x:auto;margin:0 0 1em;border-collapse:collapse}
th,td{padding:7px 12px;border:1px solid #d8dee4;text-align:left;vertical-align:top;overflow-wrap:normal}
th{background:#f6f8fa;white-space:nowrap}
td a{white-space:nowrap}
code{padding:.1em .3em;border-radius:4px;background:#eff1f3;font-size:.9em}
img{display:block;max-width:100%;border:1px solid #d8dee4;border-radius:6px}
a{color:#0969da}
@media(max-width:600px){article{margin:0;padding:20px 16px;border:0;border-radius:0}article+article{border-top:8px solid #f3f5f7}}
@media print{body{background:#fff}article{max-width:none;margin:0;padding:0;border:0}article+article{break-before:page}img,tr{break-inside:avoid}h2,h3{break-after:avoid}}
"""


def slug(title):
    """제목의 링크 주소. GitHub와 VS Code가 붙이는 것과 같은 규칙이다."""
    return re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")


def text_of(inline):
    return "".join(c.content for c in inline.children or [] if c.type in ("text", "code_inline")).strip()


class Doc:
    def __init__(self, path, number):
        self.path = Path(path).resolve()
        self.prefix = f"d{number}-"  # 여러 문서를 한 파일에 담을 때 링크가 섞이지 않게 한다
        self.tokens, self.sections, self.hidden = [], {}, set()
        self.problems, self.notes, self.images = [], [], 0
        source = MD.parse(self.path.read_text(encoding="utf-8"))
        skip = False
        for i, token in enumerate(source):
            if token.type == "heading_open" and token.tag in ("h1", "h2"):
                skip = text_of(source[i + 1]) == WORKER_SECTION
            if skip and token.type == "heading_open":
                self.hidden.add(slug(text_of(source[i + 1])))
            if not skip:
                self.tokens.append(token)
        body = None
        for i, token in enumerate(self.tokens):
            if token.type == "heading_open":
                base = name = slug(text_of(self.tokens[i + 1]))
                n = 0
                while name in self.sections:
                    n += 1
                    name = f"{base}-{n}"
                token.attrSet("id", self.prefix + name)
                body = self.sections[name] = []
            elif body is not None:
                body.append(token)

    def table(self, heading):
        """그 제목 아래 표의 줄들. 첫 줄은 열 이름이다."""
        rows, row = [], None
        for token in self.sections.get(slug(heading), []):
            if token.type == "tr_open":
                row = []
            elif token.type == "tr_close":
                rows.append(row)
                row = None
            elif token.type == "inline" and row is not None:
                row.append(token)
        return rows

    def counts(self):
        for token in self.tokens:
            if token.type == "inline" and token.content.startswith("건수:"):
                found = {k: re.search(rf"{k} (\d+)", token.content) for k in ("전체", *RESULTS)}
                if all(found.values()):
                    return {k: int(m[1]) for k, m in found.items()}
        return None

    def check_cases(self):
        rows = self.table("케이스별 결과")
        if not rows:
            if not self.table("시나리오별 결과"):
                self.problems.append("「케이스별 결과」 표가 없다")
            return
        names = [text_of(cell) for cell in rows[0]]
        if "결과" not in names:
            self.problems.append("「케이스별 결과」 표에 `결과` 열이 없다")
            return
        seen = dict.fromkeys(RESULTS, 0)
        for row in rows[1:]:
            case, result = text_of(row[0]), text_of(row[names.index("결과")])
            kind = next((r for r in RESULTS if r in result), None)
            if kind is None:
                self.problems.append(f"{case}: 결과가 통과·실패·확인 못 함이 아니다")
                continue
            seen[kind] += 1
            if kind == "확인 못 함":
                continue
            body = self.sections.get(slug(case))
            if body is None:
                self.problems.append(f"{case}: {kind}인데 `### {case}` 절이 없다")
            elif not any(is_evidence(t) for t in body):
                self.problems.append(f"{case}: {kind}를 보여 주는 그림이 없다")
        table = {"전체": sum(seen.values()), **seen}
        counts = self.counts()
        if counts is None:
            self.problems.append("맨 위에 `건수: 전체 N · 통과 N · 실패 N · 확인 못 함 N` 줄이 없다")
        elif counts != table:
            self.problems.append("건수가 「케이스별 결과」 표와 다르다. 표를 세면 " + show(table))

    def check_summary(self, others):
        rows = self.table("시나리오별 결과")
        if not rows:
            if others:
                self.problems.append("문서를 여러 개 넣을 때는 맨 앞이 전체 요약(「시나리오별 결과」 표)이어야 한다")
            return
        names = [text_of(cell) for cell in rows[0]]
        missing = [k for k in RESULTS if k not in names]
        if missing:
            self.problems.append(f"「시나리오별 결과」 표에 {', '.join(missing)} 열이 없다")
            return
        left = {doc.path.name: doc for doc in others}
        total = dict.fromkeys(("전체", *RESULTS), 0)
        for row in rows[1:]:
            href = next((c.attrGet("href") for c in row[0].children if c.type == "link_open"), "")
            doc = left.pop(Path(unquote(href)).name, None)
            counts = doc.counts() if doc else None
            if counts is None:
                self.problems.append(f"「{text_of(row[0])}」 줄이 이번에 넣은 결과 문서로 이어지지 않는다")
                continue
            if any(text_of(row[names.index(k)]) != str(counts[k]) for k in RESULTS):
                self.problems.append(f"「{text_of(row[0])}」의 건수가 결과 문서와 다르다. 결과 문서는 " + show(counts))
            for k in total:
                total[k] += counts[k]
        self.problems += [f"요약에 {name}이(가) 없다" for name in left]
        if not self.problems and self.counts() != total:
            self.problems.append("맨 위 건수가 시나리오를 더한 것과 다르다. 더하면 " + show(total))

    def check_leaks(self):
        line = 0
        for token in self.tokens:
            line = token.map[0] + 1 if token.map else line  # 표 칸에는 줄 번호가 없어 앞의 것을 쓴다
            if token.type not in ("inline", "fence", "code_block"):
                continue
            for name, pattern in LEAKS.items():
                if pattern.search(token.content):
                    self.notes.append(f"{line}번째 줄 부근: 고객이 볼 부분에 {name}이(가) 있다")

    def pack(self, docs):
        """링크를 한 파일 안의 자리로 바꾸고 그림을 담는다."""
        packed = {doc.path: doc for doc in docs}
        for token in self.tokens:
            opened = []
            for child in token.children or []:
                if child.type == "link_open":
                    opened.append(self.link(unquote(child.attrGet("href") or ""), packed))
                    if opened[-1]:
                        child.attrSet("href", opened[-1])
                    else:
                        blank(child)
                elif child.type == "link_close" and not opened.pop():
                    blank(child)
                elif child.type == "image":
                    self.embed(child)

    def link(self, href, packed):
        """HTML에서 쓸 주소. 갈 곳이 고객에게 없으면 None(글자만 남긴다)."""
        if WEB_ADDRESS.match(href):
            return href
        name, _, place = href.partition("#")
        target = (self.path.parent / name).resolve() if name else self.path
        doc = packed.get(target)
        if doc is None:
            if not target.exists():
                self.problems.append(f"링크한 파일이 없다: {href}")
            return None
        if not place:
            return f"#{doc.prefix}top"
        if place in doc.sections:
            return f"#{doc.prefix}{place}"
        if place not in doc.hidden:
            self.problems.append(f"눌러도 갈 곳이 없는 링크: {href}")
        return None

    def embed(self, image):
        src = unquote(image.attrGet("src") or "")
        file = (self.path.parent / src).resolve()
        kind = IMAGE_TYPES.get(file.suffix.lower())
        if WEB_ADDRESS.match(src) or not kind or self.path.parent not in file.parents:
            self.problems.append(f"결과 문서 폴더 안의 그림이 아니다: {src}")
        elif not file.is_file():
            self.problems.append(f"그림 파일이 없다: {src}")
        else:
            image.attrSet("src", f"data:{kind};base64,{base64.b64encode(file.read_bytes()).decode()}")
            self.images += 1

    def html(self):
        body = MD.renderer.render(self.tokens, MD.options, {})
        badge = lambda m: f'{m[1]}<span class="{BADGE[m[2]]}">{m[2]}</span></h1>'
        body = re.sub(r"(<h1[^>]*>[^<]*: )(안 됨|됨|아직 모름)</h1>", badge, body, count=1)
        return f'<article id="{self.prefix}top">\n{body}</article>\n'


def is_evidence(token):
    """그림, 「캡처 없음」, 또는 화면 없는 케이스의 응답·로그 칸."""
    if token.type in ("fence", "code_block"):
        return True
    return token.type == "inline" and (NO_IMAGE in token.content or any(c.type == "image" for c in token.children))


def blank(token):
    token.type, token.tag, token.nesting, token.content = "text", "", 0, ""


def show(counts):
    return " · ".join(f"{k} {counts[k]}" for k in ("전체", "통과", "실패", "확인 못 함"))


def main(paths):
    if not paths:
        print(__doc__)
        return 2
    docs = [Doc(path, number) for number, path in enumerate(paths, 1)]
    docs[0].check_summary(docs[1:])
    for doc in docs:
        doc.check_cases()
        doc.check_leaks()
        doc.pack(docs)
    for doc in docs:
        for line in dict.fromkeys(doc.problems):
            print(f"고칠 것 | {doc.path.name} | {line}")
        for line in dict.fromkeys(doc.notes):
            print(f"볼 것   | {doc.path.name} | {line}")
    if any(doc.problems for doc in docs):
        print("HTML을 만들지 않았다. 결과 문서를 고친 뒤 다시 돌린다.")
        return 1
    title = next((text_of(docs[0].tokens[i + 1]) for i, t in enumerate(docs[0].tokens) if t.tag == "h1"), docs[0].path.stem)
    page = (
        '<!doctype html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; img-src data:; style-src 'unsafe-inline'\">\n"
        f"<title>{escape(title)}</title>\n<style>{STYLE}</style>\n</head>\n<body>\n"
        + "".join(doc.html() for doc in docs)
        + "</body>\n</html>\n"
    )
    out = docs[0].path.with_suffix(".html")
    out.write_text(page, encoding="utf-8")
    size = out.stat().st_size / 1_000_000
    print(f"만들었다: {out} (그림 {sum(doc.images for doc in docs)}장, {size:.1f}MB)")
    if size > BIG_MB:
        print(f"볼 것   | {BIG_MB}MB가 넘어 메일로 보내기 어려울 수 있다")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
