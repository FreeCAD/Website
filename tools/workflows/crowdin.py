# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 FreeCAD
# SPDX-FileNotice: Part of the FreeCAD website.


"""
Bridge Hugo Markdown pages and Crowdin without exposing Hugo syntax to translators.

Crowdin never sees a Markdown file. Each English page is split into its
translatable strings, written as Chrome JSON (message + description used as
context) under crowdin_work/. Translated pages are rebuilt from the English
page itself, so front matter keys, shortcode syntax and non-text parameters,
URLs, inline code, HTML and Markdown attributes always come from English.
Anything inside a string that is not prose is masked as {0}, {1}...; a
translation that loses or invents a placeholder is discarded for English.

  extract [--translations]   write crowdin_work/en/*.json for upload; with
                             --translations, also align existing
                             content/<lang> pages and write their strings
                             under crowdin_work/<lang>/ (one-time bootstrap)
  apply                      rebuild content/<lang> pages from the
                             crowdin_work/<lang>/*.json Crowdin downloaded,
                             and drop untracked theme string files Crowdin
                             downloaded for languages the site does not have
  check                      verify every page survives an untranslated
                             round trip and report translation alignment
"""


import argparse
import hashlib
import json
import logging
import re
import shutil
import subprocess
import sys

from dataclasses import dataclass
from pathlib import Path


ROOT: Path = Path(__file__).resolve().parents[2]
CONTENT: Path = ROOT / "content"
WORK: Path = ROOT / "crowdin_work"
LANGUAGES_CONFIG: Path = ROOT / "config/_default/languages.yaml"
THEME_I18N: Path = ROOT / "themes/trigo/i18n"
SOURCE_LANG: str = "en"

SOURCE_GLOBS: tuple[str, ...] = ("**/_index.md",)
EXCLUDED_DIRS: tuple[str, ...] = ("admin", "author", "dev")

FRONT_MATTER_FIELDS: set[str] = {
    "title",
    "linkTitle",
    "description",
    "cover.caption",
    "buttons[].label",
}

SHORTCODE_PARAMS: dict[str, dict[str, int]] = {
    "abbr": {"title": 1},
    "block": {"content": 0, "title": 1},
    "branch": {"label": 0},
    "button": {"label": 1},
    "canvas": {"title": 2},
    "details": {"summary": 0, "title": 3},
    "leaf": {"label": 0},
    "marker": {"label": 0},
    "pdf": {"title": 1},
    "tab": {"label": 0},
    "tree": {"label": 0},
    "video": {"caption": 2},
}
CONTEXT_SHORTCODES: set[str] = {"block", "details", "tab"}

KIND_LABELS: dict[str, str] = {
    "front matter title": "Page title",
    "front matter linkTitle": "Short page title, used in menus",
    "front matter description": "Page description, used in search results and page cards",
    "front matter cover.caption": "Cover image caption",
    "front matter buttons[].label": "Button label at the top of the page",
    "details shortcode summary": "Title of a collapsible section",
    "quote": "Quotation",
    "image alt text": "Image description (alt text, read aloud by screen readers)",
}

MASK_RE = re.compile(
    r"(?P<link>\]\()(?P<target><[^>\n]*>|[^\s()]+(?:\([^\s()]*\))*)"
    r"|(?P<ref>\])(?P<label>\[[^\]\n]*\])"
    r"|\{\{[<%].*?[%>]\}\}"
    r"|<!--.*?-->"
    r"|(?P<tick>`+).+?(?P=tick)"
    r"|</?[A-Za-z][^<>\n]*>"
    r"|\{[^{}\s][^{}\n]*\}"
    r"|https?://[^\s<>()\[\]]+",
    re.DOTALL,
)
PLACEHOLDER_RE = re.compile(r"\{(\d+)\}")
LETTER_RE = re.compile(r"[^\W\d_]")

SHORTCODE_RE = re.compile(
    r"\{\{(?P<open>[<%])\s*(?P<close>/?)\s*(?P<name>[\w-]+)(?P<params>.*?)\s*/?[%>]\}\}"
)
SHORTCODE_LINE_RE = re.compile(r"^\s*(?:\{\{[<%].*?[%>]\}\}\s*)+$")
PARAM_RE = re.compile(r'(?:(?P<name>[\w-]+)=)?(?P<value>"(?:[^"\\]|\\.)*"|`[^`]*`|[^\s"`]+)')

FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
HEADING_RE = re.compile(r"^(?P<prefix>\s*#{1,6}\s+)(?P<text>.*?)(?P<suffix>\s*\{[^{}]*\}\s*|(?:\s+#+)?\s*)$")
LIST_RE = re.compile(r"^(?P<prefix>\s*(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s+)?)(?P<text>.*)$")
QUOTE_RE = re.compile(r"^(?P<prefix>\s*(?:>\s?)+)(?P<text>.*)$")
TABLE_RE = re.compile(r"^\s*\|")
TABLE_RULE_RE = re.compile(r"^[\s|:-]+$")
IMAGE_RE = re.compile(r"^(?P<prefix>\s*!\[)(?P<text>[^\]]*)(?P<suffix>\]\([^()]*\)\s*)$")
LINK_DEF_RE = re.compile(r"^\s*\[[^\]]+\]:\s")
FRONT_MATTER_RE = re.compile(r"\A---\n(.*?)^---$", re.DOTALL | re.MULTILINE)
DRAFT_RE = re.compile(r"^draft: *true *$", re.MULTILINE)
HARD_BREAK_RE = re.compile(r"( {2,}|\\)$")

FM_LINE_RE = re.compile(r"^(?P<indent> *)(?P<dash>- +)?(?P<key>[\w.-]+):(?P<sep> *)(?P<value>.*?) *$")
YAML_PLAIN_UNSAFE_RE = re.compile(r"""^[-?:,\[\]{}#&*!|>'"%@`\s]|: | #|:$|\s$""")
YAML_NUMBER_RE = re.compile(r"^[-+.]?\d[\d._eE+-]*$")
YAML_KEYWORDS: set[str] = {"", "~", "null", "true", "false", "yes", "no", "on", "off"}


@dataclass
class Segment:
    raw: str
    text: str
    tokens: list[str]
    style: str
    kind: str
    line: int
    section: str
    heading: str

    @property
    def key(self) -> str:
        digest = hashlib.sha1(f"{self.kind}\n{self.text}".encode("utf-8")).hexdigest()[:8]
        kind = self.kind.replace("front matter ", "page ").replace(" shortcode ", " ")
        words = slug(PLACEHOLDER_RE.sub(" ", self.text)).split("-")[:6]
        return f"{slug(kind)}.{'-'.join(words)[:40].strip('-') or 'text'}.{digest}"

    @property
    def label(self) -> str:
        if self.kind in KIND_LABELS:
            return KIND_LABELS[self.kind]
        name, _, param = self.kind.partition(" shortcode ")
        return f"{name.capitalize()} {param}" if param else self.kind.capitalize()

    def context(self, rel: Path) -> str:
        lines = [self.label]
        if self.section:
            lines.append(f"Section: {self.section}")
        if self.heading and self.heading != self.section:
            lines.append(f"Heading: {self.heading}")
        if self.tokens:
            shown = ", ".join(f"{{{n}}} = {shorten(t)}" for n, t in enumerate(self.tokens))
            lines.append(f"Keep these placeholders unchanged: {shown}")
        lines.append(f"Page: {page_url(rel)} (source line {self.line})")
        lines.append("")
        lines.append(f"String ID: {self.key} (internal reference for the website sync, nothing to translate)")
        return "\n".join(lines)


Piece = str | Segment


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def page_url(rel: Path) -> str:
    parts = list(rel.parent.parts)
    if rel.stem not in ("_index", "index"):
        parts.append(rel.stem)
    return "/" + "".join(part + "/" for part in parts)


def shorten(text: str, limit: int = 40) -> str:
    return text if len(text) <= limit else text[: limit - 3] + "..."


def mask(text: str) -> tuple[str, list[str]]:
    tokens: list[str] = []

    def hide(token: str) -> str:
        tokens.append(token)
        return "{%d}" % (len(tokens) - 1)

    def replace(match: re.Match) -> str:
        if match["link"]:
            return match["link"] + hide(match["target"])
        if match["ref"]:
            return match["ref"] + hide(match["label"])
        return hide(match[0])

    return MASK_RE.sub(replace, text), tokens


def unmask(translation: str, tokens: list[str]) -> str | None:
    found = sorted(int(n) for n in PLACEHOLDER_RE.findall(translation))
    if found != list(range(len(tokens))):
        return None
    return PLACEHOLDER_RE.sub(lambda m: tokens[int(m[1])], translation)


def has_prose(masked: str) -> bool:
    return bool(LETTER_RE.search(PLACEHOLDER_RE.sub("", masked)))


def yaml_scalar(text: str) -> str:
    if (
        YAML_PLAIN_UNSAFE_RE.search(text)
        or text.lower() in YAML_KEYWORDS
        or YAML_NUMBER_RE.match(text)
        or "\n" in text
    ):
        return json.dumps(text, ensure_ascii=False)
    return text


def yaml_value(raw: str) -> str | None:
    if raw.startswith('"') and raw.endswith('"') and len(raw) > 1:
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return None
    if raw.startswith("'") and raw.endswith("'") and len(raw) > 1:
        return raw[1:-1].replace("''", "'")
    if not raw or raw[0] in "|>[{&*!" or " #" in raw:
        return None
    return raw


def shortcode_value(raw: str) -> str:
    if raw.startswith('"'):
        return raw[1:-1].replace('\\"', '"')
    if raw.startswith("`"):
        return raw[1:-1]
    return raw


def encode(segment: Segment, translation: str) -> str | None:
    flat = re.sub(r"\s*\n\s*", " ", translation).strip()
    if not flat:
        return None
    value = unmask(flat, segment.tokens)
    if value is None:
        return None
    if segment.style == "yaml":
        return yaml_scalar(value)
    if segment.style == "shortcode":
        return '"' + value.replace('"', '\\"') + '"'
    if segment.style == "image":
        return value.replace("[", "\\[").replace("]", "\\]")
    if segment.style == "table":
        return re.sub(r"(?<!\\)\|", r"\\|", value)
    return value


class PageParser:
    def __init__(self, rel: Path):
        self.rel = rel
        self.pieces: list[Piece] = []
        self.section = ""
        self.heading = ""
        self.paragraph: list[tuple[int, str, str]] = []

    def literal(self, text: str) -> None:
        self.pieces.append(text)

    def segment(self, raw: str, text: str, style: str, kind: str, line: int) -> None:
        masked, tokens = mask(text)
        if not has_prose(masked):
            self.literal(raw)
            return
        self.pieces.append(Segment(raw, masked, tokens, style, kind, line, self.section, self.heading))

    def parse(self, text: str) -> list[Piece]:
        lines = text.split("\n")
        start = 0
        if lines and lines[0] == "---":
            end = next((i for i in range(1, len(lines)) if lines[i] == "---"), None)
            if end is not None:
                self.literal("---\n")
                self.front_matter(lines[1:end], 2)
                self.literal("---")
                if end + 1 == len(lines):
                    return self.pieces
                self.literal("\n")
                start = end + 1
        self.body(lines[start:], start + 1)
        return self.pieces

    def front_matter(self, lines: list[str], first_line: int) -> None:
        stack: list[tuple[int, str]] = []
        for number, line in enumerate(lines, first_line):
            match = FM_LINE_RE.match(line)
            if not match:
                self.literal(line + "\n")
                continue
            indent = len(match["indent"])
            column = indent + len(match["dash"] or "")
            if match["dash"]:
                while stack and (stack[-1][0] > indent or (stack[-1][0] == indent and stack[-1][1] == "[]")):
                    stack.pop()
                stack.append((indent, "[]"))
            else:
                while stack and stack[-1][0] >= column:
                    stack.pop()
            path = ".".join([name for _, name in stack] + [match["key"]]).replace(".[]", "[]")
            stack.append((column, match["key"]))
            raw = match["value"]
            if path not in FRONT_MATTER_FIELDS or not raw:
                self.literal(line + "\n")
                continue
            value = yaml_value(raw)
            if value is None:
                logging.warning("%s:%d: front matter %s is not a simple scalar, left untranslated",
                                self.rel, number, path)
                self.literal(line + "\n")
                continue
            self.literal(line[: match.start("value")])
            self.segment(raw, value, "yaml", f"front matter {path}", number)
            self.literal(line[match.end("value") :] + "\n")

    def body(self, lines: list[str], first_line: int) -> None:
        fence = ""
        comment = False
        for number, line in enumerate(lines, first_line):
            newline = "\n" if number < first_line + len(lines) - 1 else ""
            if fence:
                self.literal(line + newline)
                if line.strip().startswith(fence):
                    fence = ""
                continue
            if comment:
                self.literal(line + newline)
                comment = "-->" not in line
                continue
            if (match := FENCE_RE.match(line)):
                self.flush()
                fence = match[1]
                self.literal(line + newline)
                continue
            if line.lstrip().startswith("<!--") and "-->" not in line:
                self.flush()
                comment = True
                self.literal(line + newline)
                continue
            if not self.block_line(line, number):
                self.paragraph_line(line, number, newline)
                continue
            self.literal(newline)
        self.flush()

    def block_line(self, line: str, number: int) -> bool:
        if not line.strip() or LINK_DEF_RE.match(line):
            self.flush()
            self.literal(line)
            return True
        if SHORTCODE_LINE_RE.match(line):
            self.flush()
            self.shortcodes(line, number)
            return True
        if (match := HEADING_RE.match(line)):
            self.flush()
            self.literal(match["prefix"])
            self.segment(match["text"], match["text"], "markdown", "heading", number)
            self.literal(match["suffix"])
            self.heading = mask(match["text"])[0]
            return True
        if (match := IMAGE_RE.match(line)):
            self.flush()
            self.literal(match["prefix"])
            self.segment(match["text"], match["text"], "image", "image alt text", number)
            self.literal(match["suffix"])
            return True
        if TABLE_RE.match(line):
            self.flush()
            self.table_row(line, number)
            return True
        for regex, kind in ((LIST_RE, "list item"), (QUOTE_RE, "quote")):
            if (match := regex.match(line)):
                self.flush()
                self.literal(match["prefix"])
                self.segment(match["text"], match["text"], "markdown", kind, number)
                return True
        return False

    def paragraph_line(self, line: str, number: int, newline: str) -> None:
        if not has_prose(mask(line)[0]):
            self.flush()
            self.literal(line + newline)
            return
        self.paragraph.append((number, line, newline))
        if HARD_BREAK_RE.search(line):
            self.flush()

    def flush(self) -> None:
        if not self.paragraph:
            return
        number, first, _ = self.paragraph[0]
        newline = self.paragraph[-1][2]
        indent = first[: len(first) - len(first.lstrip())]
        raw = "\n".join(line for _, line, _ in self.paragraph)[len(indent) :]
        suffix = ""
        if (match := HARD_BREAK_RE.search(raw)):
            suffix = match[0]
            raw = raw[: match.start()]
        text = " ".join(line.strip() for line in raw.split("\n"))
        self.paragraph = []
        self.literal(indent)
        self.segment(raw, text, "markdown", "paragraph", number)
        self.literal(suffix + newline)

    def table_row(self, line: str, number: int) -> None:
        if TABLE_RULE_RE.match(line):
            self.literal(line)
            return
        for part in re.split(r"(?<!\\)(\|)", line):
            stripped = part.strip()
            if part == "|" or not stripped:
                self.literal(part)
                continue
            lead = part[: len(part) - len(part.lstrip())]
            trail = part[len(part.rstrip()) :]
            self.literal(lead)
            self.segment(stripped, stripped, "table", "table cell", number)
            self.literal(trail)

    def shortcodes(self, line: str, number: int) -> None:
        position = 0
        for code in SHORTCODE_RE.finditer(line):
            if code["close"]:
                self.heading = ""
                if code["name"] in CONTEXT_SHORTCODES:
                    self.section = ""
                continue
            wanted = SHORTCODE_PARAMS.get(code["name"])
            if not wanted:
                continue
            by_position = {index: name for name, index in wanted.items()}
            positional = 0
            for param in PARAM_RE.finditer(code["params"]):
                name = param["name"]
                if name is None:
                    name = by_position.get(positional)
                    positional += 1
                elif name not in wanted:
                    continue
                if name is None:
                    continue
                start = code.start("params") + param.start("value")
                end = code.start("params") + param.end("value")
                value = shortcode_value(param["value"])
                self.literal(line[position:start])
                self.segment(line[start:end], value, "shortcode", f"{code['name']} shortcode {name}", number)
                position = end
                if code["name"] in CONTEXT_SHORTCODES and name in ("title", "summary", "label"):
                    self.section = mask(value)[0]
        self.literal(line[position:])


def parse_page(path: Path, rel: Path) -> list[Piece]:
    return PageParser(rel).parse(path.read_text(encoding="utf-8"))


def segments(pieces: list[Piece]) -> list[Segment]:
    return [piece for piece in pieces if isinstance(piece, Segment)]


def render(pieces: list[Piece], translations: dict[str, str], rel: Path, lang: str) -> tuple[str, int, int]:
    output: list[str] = []
    translated = total = 0
    for piece in pieces:
        if isinstance(piece, str):
            output.append(piece)
            continue
        total += 1
        candidate = translations.get(piece.key)
        if candidate is None or candidate == piece.text:
            output.append(piece.raw)
            continue
        encoded = encode(piece, candidate)
        if encoded is None:
            logging.warning("%s/%s:%d: %s translation dropped, placeholders do not match %r",
                            lang, rel, piece.line, piece.kind, piece.text)
            output.append(piece.raw)
            continue
        output.append(encoded)
        translated += 1
    return "".join(output), translated, total


def align(source: list[Segment], target: list[Segment]) -> dict[str, str] | None:
    if len(source) != len(target) or any(s.kind != t.kind for s, t in zip(source, target)):
        return None
    result: dict[str, str] = {}
    for src, dst in zip(source, target):
        if dst.text == src.text or sorted(dst.tokens) != sorted(src.tokens):
            continue
        free: dict[str, list[int]] = {}
        for index, token in enumerate(src.tokens):
            free.setdefault(token, []).append(index)
        renumber = [free[token].pop(0) for token in dst.tokens]
        result.setdefault(src.key, PLACEHOLDER_RE.sub(lambda m: "{%d}" % renumber[int(m[1])], dst.text))
    return result


def chrome_json(pieces: list[Piece], rel: Path, messages: dict[str, str] | None = None) -> str:
    data: dict[str, dict[str, str]] = {}
    for segment in segments(pieces):
        message = segment.text if messages is None else messages.get(segment.key)
        if message is None:
            continue
        data.setdefault(segment.key, {"message": message, "description": segment.context(rel)})
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def configured_languages() -> list[str]:
    text = LANGUAGES_CONFIG.read_text(encoding="utf-8")
    languages = re.findall(r"^([a-z]{2,3}(?:-[A-Za-z]+)?):\s*$", text, re.MULTILINE)
    return [lang for lang in languages if lang != SOURCE_LANG]


def is_draft(path: Path) -> bool:
    front_matter = FRONT_MATTER_RE.match(path.read_text(encoding="utf-8"))
    return bool(front_matter and DRAFT_RE.search(front_matter[1]))


def source_pages() -> list[Path]:
    base = CONTENT / SOURCE_LANG
    found = {path.relative_to(base) for pattern in SOURCE_GLOBS for path in base.glob(pattern)}
    return sorted(
        rel for rel in found
        if not set(rel.parts[:-1]) & set(EXCLUDED_DIRS) and not is_draft(base / rel)
    )


def work_file(lang: str, rel: Path) -> Path:
    parts = list(rel.parent.parts)
    if rel.stem not in ("_index", "index"):
        parts.append(rel.stem)
    return WORK / lang / (".".join(parts or ["homepage"]) + ".json")


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def extract(with_translations: bool) -> int:
    shutil.rmtree(WORK, ignore_errors=True)
    for rel in source_pages():
        pieces = parse_page(CONTENT / SOURCE_LANG / rel, rel)
        write(work_file(SOURCE_LANG, rel), chrome_json(pieces, rel))
        logging.info("%s: %d strings", rel, len(segments(pieces)))
        if not with_translations:
            continue
        for lang in configured_languages():
            page = CONTENT / lang / rel
            if not page.exists():
                continue
            messages = align(segments(pieces), segments(parse_page(page, rel)))
            if messages is None:
                logging.warning("%s/%s: structure differs from English, not uploaded", lang, rel)
                continue
            write(work_file(lang, rel), chrome_json(pieces, rel, messages))
            logging.info("%s/%s: %d existing translations", lang, rel, len(messages))
    return 0


def prune_theme_strings(languages: list[str]) -> None:
    listing = subprocess.run(
        ["git", "ls-files", "--others", "--exclude-standard", "--", str(THEME_I18N)],
        cwd=ROOT, capture_output=True, text=True, check=True,
    )
    for name in listing.stdout.split():
        path = ROOT / name
        if path.suffix == ".yaml" and path.stem not in languages:
            path.unlink()
            logging.info("%s: not a configured site language, removed", name)


def apply() -> int:
    languages = configured_languages()
    prune_theme_strings(languages + [SOURCE_LANG])
    if WORK.exists():
        for folder in sorted(WORK.iterdir()):
            if folder.is_dir() and folder.name not in languages + [SOURCE_LANG]:
                logging.info("%s: not a configured site language, ignored", folder.name)
    for rel in source_pages():
        pieces = parse_page(CONTENT / SOURCE_LANG / rel, rel)
        for lang in languages:
            downloaded = work_file(lang, rel)
            if not downloaded.exists():
                continue
            data = json.loads(downloaded.read_text(encoding="utf-8"))
            translations = {key: entry["message"] for key, entry in data.items() if isinstance(entry, dict)}
            text, translated, total = render(pieces, translations, rel, lang)
            if not translated:
                continue
            target = CONTENT / lang / rel
            if target.exists() and align(segments(pieces), segments(parse_page(target, rel))) is None:
                logging.warning("%s/%s: existing page does not match the English structure, replaced", lang, rel)
            write(target, text)
            logging.info("%s/%s: %d/%d strings translated", lang, rel, translated, total)
    return 0


def check() -> int:
    failures = 0
    for rel in source_pages():
        for lang in [SOURCE_LANG] + configured_languages():
            page = CONTENT / lang / rel
            if not page.exists():
                continue
            original = page.read_text(encoding="utf-8")
            pieces = parse_page(page, rel)
            text, _, _ = render(pieces, {}, rel, lang)
            if text != original:
                logging.error("%s/%s: round trip changed the page", lang, rel)
                failures += 1
            elif lang == SOURCE_LANG:
                logging.info("%s: %d strings, round trip ok", rel, len(segments(pieces)))
            else:
                source = segments(parse_page(CONTENT / SOURCE_LANG / rel, rel))
                aligned = align(source, segments(pieces))
                status = "does not align with English" if aligned is None else f"{len(aligned)} strings align"
                logging.info("%s/%s: round trip ok, %s", lang, rel, status)
    return 1 if failures else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    extract_parser = commands.add_parser("extract", help="write source strings for Crowdin")
    extract_parser.add_argument("--translations", action="store_true", help="also export existing translated pages")
    commands.add_parser("apply", help="rebuild translated pages from Crowdin strings")
    commands.add_parser("check", help="verify parsing round trips")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    if args.command == "extract":
        return extract(args.translations)
    if args.command == "apply":
        return apply()
    return check()


if __name__ == "__main__":
    sys.exit(main())
