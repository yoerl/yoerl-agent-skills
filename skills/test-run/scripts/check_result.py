#!/usr/bin/env python3
"""테스트 결과 문서(md)의 건수·그림·링크를 점검한다. 파일을 만들거나 고치지 않는다.

쓰는 법 (markdown-it-py가 필요하다)
  python check_result.py 결과.md
  python check_result.py 요약.md 결과1.md 결과2.md

- '고칠 것'이 있으면 끝 코드 1, 없으면 0.
- 「작업자 기록」 절은 점검하지 않는다.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

from markdown_it import MarkdownIt

WORKER_SECTION = "작업자 기록"
RESULTS = ("확인 못 함", "실패", "통과")
NO_IMAGE = "캡처 없음"
IMAGE_TYPES = (".png", ".jpg", ".jpeg", ".webp")
WEB_ADDRESS = re.compile(r"[a-z][a-z0-9+.-]*:", re.I)
LEAKS = {
    "주소": re.compile(r"https?://|localhost:\d+"),
    "이메일": re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),
    "전화번호": re.compile(r"(?<!\d)0\d{1,2}[-. ]\d{3,4}[-. ]\d{4}(?!\d)"),
}
MD = MarkdownIt("commonmark", {"html": False}).enable("table")


def slug(title):
    """제목의 링크 주소. GitHub와 VS Code가 붙이는 것과 같은 규칙이다."""
    return re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")


def text_of(inline):
    return "".join(c.content for c in inline.children or [] if c.type in ("text", "code_inline")).strip()


class Doc:
    def __init__(self, path):
        self.path = Path(path).resolve()
        self.tokens, self.sections, self.hidden = [], {}, set()
        self.problems, self.notes = [], []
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

    def check_links(self, docs):
        """링크가 갈 곳이 있고 그림 파일이 있는지 본다."""
        given = {doc.path: doc for doc in docs}
        for token in self.tokens:
            for child in token.children or []:
                if child.type == "link_open":
                    self.check_link(unquote(child.attrGet("href") or ""), given)
                elif child.type == "image":
                    self.check_image(unquote(child.attrGet("src") or ""))

    def check_link(self, href, given):
        if WEB_ADDRESS.match(href):
            return
        name, _, place = href.partition("#")
        target = (self.path.parent / name).resolve() if name else self.path
        doc = given.get(target)
        if doc is None:
            if not target.exists():
                self.problems.append(f"링크한 파일이 없다: {href}")
        elif place and place not in doc.sections and place not in doc.hidden:
            self.problems.append(f"눌러도 갈 곳이 없는 링크: {href}")

    def check_image(self, src):
        file = (self.path.parent / src).resolve()
        if WEB_ADDRESS.match(src) or file.suffix.lower() not in IMAGE_TYPES or self.path.parent not in file.parents:
            self.problems.append(f"결과 문서 폴더 안의 그림이 아니다: {src}")
        elif not file.is_file():
            self.problems.append(f"그림 파일이 없다: {src}")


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
    docs = [Doc(path) for path in paths]
    docs[0].check_summary(docs[1:])
    for doc in docs:
        doc.check_cases()
        doc.check_leaks()
        doc.check_links(docs)
    for doc in docs:
        for line in dict.fromkeys(doc.problems):
            print(f"고칠 것 | {doc.path.name} | {line}")
        for line in dict.fromkeys(doc.notes):
            print(f"볼 것   | {doc.path.name} | {line}")
    if any(doc.problems for doc in docs):
        print("고칠 것이 있다. 결과 문서를 고친 뒤 다시 돌린다.")
        return 1
    print(f"점검 통과: 문서 {len(docs)}개")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
