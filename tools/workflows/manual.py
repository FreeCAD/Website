#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# SPDX-FileCopyrightText: 2026 FreeCAD
# SPDX-FileNotice: Part of the FreeCAD website.

"""Build "A FreeCAD manual", as PDF or EPUB, from its pages on the FreeCAD wiki.

Usage: manual.py --lang fr --cache DIR --out manual_fr.pdf manual_fr.epub

Needs Debian's weasyprint, python3-bs4 and poppler-utils. Chapters and their order come from
the wiki page Manual:Summary. Everything fetched is kept in the cache
directory; --refresh fetches the text again. The requests stay under the
wiki's limit of 2 a second for clients that aren't browsers.
"""

import argparse
import copy
import datetime
import hashlib
import html
import json
import math
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import NamedTuple

from bs4 import BeautifulSoup, Comment

BASE = "https://wiki.freecad.org/"
USER_AGENT = "FreeCAD-manual-builder/1.0 (python-urllib)"
INTERVAL = 0.6  # seconds between requests
MAX_WIDTH, MAX_HEIGHT = 640, 560  # CSS pixels; the page has room for 650 by 960
ICON_SIZE = 64  # SVG images up to this size are embedded as PNG

LABELS = {
    "en": {
        "title": "A FreeCAD manual",
        "contents": "Contents",
        "edition": "Built from the FreeCAD wiki on {date}",
        "credit": "Written by Yorik van Havre and the FreeCAD community. "
                  "Published under a Creative Commons Attribution license.",
        "online": "The current version is online at",
    },
    "fr": {
        "title": "Manuel FreeCAD",
        "contents": "Table des matières",
        "edition": "Généré à partir du wiki FreeCAD le {date}",
        "credit": "Écrit par Yorik van Havre et la communauté FreeCAD. "
                  "Publié sous licence Creative Commons Attribution.",
        "online": "La version à jour est en ligne :",
    },
}

CSS = """
@page { size: A4; margin: 20mm 19mm 22mm;
  @bottom-center { content: counter(page); font-size: 8.5pt; color: #555 } }
@page cover { @bottom-center { content: none } }
@page part { @bottom-center { content: none } }
body { font: 9.5pt/1.5 "DejaVu Sans", sans-serif; color: #1a1a1a; margin: 0 }
a { color: #0b57a4; text-decoration: none }
.cover { page: cover; text-align: center; padding-top: 60mm; break-after: page }
.cover img { width: 45mm }
.cover h1 { font-size: 32pt; margin: 14mm 0 6mm; bookmark-level: none }
.cover .credit { margin-top: 50mm; font-size: 9pt; color: #444 }
.contents { break-after: page }
.contents h1 { bookmark-level: 1 }
.contents ul { list-style: none; margin: 0; padding: 0 }
.contents ul ul { padding-left: 6mm }
.contents li { margin: 1mm 0 }
.contents .part-name { font-weight: bold; margin-top: 4mm }
.contents a { color: inherit }
.contents a::after { content: leader(".") target-counter(attr(href), page) }
.part { page: part; break-before: page; break-after: page; padding-top: 90mm; text-align: center }
.part h1 { font-size: 28pt; bookmark-level: 1 }
.chapter { break-before: page }
.chapter > h1 { bookmark-level: 2 }
.chapter.top > h1 { bookmark-level: 1 }
h1 { font-size: 20pt; line-height: 1.25; margin: 0 0 6mm }
h2, h3 { font-size: 13pt; margin: 6mm 0 2mm; bookmark-level: 3 }
h4, h5, h6 { font-size: 10pt; margin: 4mm 0 1mm; bookmark-level: none }
h1, h2, h3, h4, h5, h6 { break-after: avoid }
p { margin: 0 0 2.5mm; orphans: 2; widows: 2 }
img { vertical-align: middle }
img.big { display: block; margin: 3mm auto; break-inside: avoid }
figure { margin: 3mm 0; break-inside: avoid; text-align: center }
figcaption { font-size: 8.5pt; color: #444 }
pre { font: 8pt/1.4 "DejaVu Sans Mono", monospace; background: #f4f5f7; border: 0.3mm solid #d8dbe0;
  padding: 2mm 3mm; margin: 2mm 0 3mm; white-space: pre-wrap; overflow-wrap: anywhere }
code, tt { font: 8.5pt "DejaVu Sans Mono", monospace; background: #f4f5f7 }
table { border-collapse: collapse; max-width: 100%; margin: 2mm 0 }
table.wikitable { width: 100% !important }
.wikitable td, .wikitable th { border: 0.2mm solid #bbb; padding: 1.5mm 2mm; vertical-align: top }
tr { break-inside: avoid }
.k, .kn, .ow { color: #0033a0 } .s1, .s2, .sa { color: #1a6b2a } .c1 { color: #666 } .mi, .mf { color: #8a3b00 }
"""

EPUB_CSS = """
body { line-height: 1.5; margin: 0 3% }
h1, h2, h3, h4 { line-height: 1.25; page-break-after: avoid }
a { color: #0b57a4; text-decoration: none }
img { max-width: 100%; vertical-align: middle }
img.big { display: block; margin: 0.8em auto; height: auto }
figure { margin: 0.8em 0; text-align: center }
pre { font-family: monospace; font-size: 0.85em; background: #f4f5f7; padding: 0.5em; white-space: pre-wrap }
code { font-family: monospace; background: #f4f5f7 }
table { border-collapse: collapse; width: 100%; margin: 0.8em 0 }
.wikitable td, .wikitable th { border: 1px solid #bbb; padding: 0.3em; vertical-align: top }
.title, .part { text-align: center; margin-top: 30% }
.cover { margin: 0; text-align: center }
.cover img { max-height: 100% }
"""
# The attributes kept in the EPUB, which allows fewer than browsers do.
EPUB_ATTRIBUTES = {"id", "class", "href", "src", "alt", "style", "lang", "dir", "title",
                   "colspan", "rowspan", "start"}


class Chapter(NamedTuple):
    number: int
    title: str
    sections: list  # (id, name)
    content: object  # BeautifulSoup element


class Book(NamedTuple):
    lang: str
    labels: dict
    parts: list  # (name or None, [Chapter])
    logo: Path
    online: str
    date: str


class Wiki:
    def __init__(self, cache):
        self.cache = cache
        self.images = cache / "img"
        self.images.mkdir(parents=True, exist_ok=True)
        self.next_request = 0.0
        self.problems = []

    def get(self, url):
        for attempt in range(4):
            time.sleep(max(0.0, self.next_request - time.monotonic()))
            self.next_request = time.monotonic() + INTERVAL
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            try:
                with urllib.request.urlopen(request, timeout=30) as response:
                    return response.read()
            except urllib.error.HTTPError as error:
                if error.code not in (429, 502, 503, 504) or attempt == 3:
                    raise
            except OSError:  # no connection, or a timeout
                if attempt == 3:
                    raise
            time.sleep(5 * (attempt + 1))

    def page(self, title):
        query = urllib.parse.urlencode({
            "action": "parse", "page": title, "prop": "text|displaytitle|revid",
            "redirects": 1, "disableeditsection": 1, "format": "json", "formatversion": 2})
        answer = json.loads(self.get(f"{BASE}api.php?{query}"))
        if "error" in answer:
            raise LookupError(f"{title}: {answer['error'].get('info')}")
        return answer["parse"]

    def image(self, img):
        """Return the cached file of an <img>, at its highest resolution."""
        source = img["src"]
        if img.get("srcset"):
            source = img["srcset"].split(",")[-1].split()[0]
        url = urllib.parse.urljoin(BASE, source)
        if not url.startswith(BASE):
            self.problems.append(f"image outside the wiki dropped: {url}")
            return None
        suffix = Path(urllib.parse.urlparse(url).path).suffix.lower()
        path = self.images / (hashlib.sha1(url.encode()).hexdigest()[:16] + suffix)
        if not path.exists():
            try:
                path.write_bytes(self.get(url))
            except OSError as error:
                self.problems.append(f"image not fetched: {url} ({error})")
                return None
        return without_square_gradients(path) if suffix == ".svg" else path


def without_square_gradients(path):
    """Return the SVG with gradients at exactly 45 degrees turned slightly.

    WeasyPrint's output for such a gradient makes Poppler (Evince, Okular)
    hang on the page; half a percent on two coefficients avoids it.
    """
    def nudge(match):
        values = [float(value) for value in re.split(r"[\s,]+", match[2].strip())]
        if len(values) == 6 and any(math.isclose(abs(x), abs(y), rel_tol=1e-3)
                                    for x, y in (values[0:2], values[2:4])):
            values[0] *= 1.005
            values[3] *= 1.005
            return match[1] + ",".join(map(repr, values)) + match[3]
        return match[0]

    text = path.read_bytes().decode("utf-8", "surrogateescape")
    fixed = re.sub(r"""(gradientTransform\s*=\s*["']\s*matrix\()([^)]*)(\))""", nudge, text)
    if fixed == text:
        return path
    copy = path.with_suffix(".fixed.svg")
    copy.write_bytes(fixed.encode("utf-8", "surrogateescape"))
    return copy


def key_of(title, lang):
    """Normalize a Manual: title: no language suffix, case or underscores."""
    title = urllib.parse.unquote(title).replace("_", " ").strip()
    return title.removesuffix(f"/{lang}").casefold()


def split_link(href, lang):
    """Return (chapter key, fragment) if href is a wiki page in Manual:."""
    url = urllib.parse.urlparse(urllib.parse.urljoin(BASE, href))
    if url.netloc != urllib.parse.urlparse(BASE).netloc:
        return None
    title = urllib.parse.parse_qs(url.query).get("title", [url.path.lstrip("/")])[0]
    key = key_of(title, lang)
    return (key, urllib.parse.unquote(url.fragment)) if key.startswith("manual:") else None


def read_outline(summary, lang):
    """Return [(part name or None, [(title, key)])]."""
    def chapter(item):
        link = item.find("a", recursive=False)
        key, _ = split_link(link["href"], lang)
        title = urllib.parse.unquote(urllib.parse.urlparse(link["href"]).path.lstrip("/")).replace("_", " ")
        return title, key

    outline = []
    soup = BeautifulSoup(summary, "lxml")
    for item in soup.select_one(".mw-parser-output > ul").find_all("li", recursive=False):
        if item.find("a", recursive=False):
            outline.append((None, [chapter(item)]))
        else:
            name = item.find(string=True, recursive=False).strip()
            items = item.find("ul", recursive=False).find_all("li", recursive=False)
            outline.append((name, [chapter(i) for i in items]))
    return outline


def load(wiki, lang, refresh):
    """Return the outline and {key: parsed page}, from the cache if possible."""
    store = wiki.cache / f"{lang}.chapters.json"
    if store.exists() and not refresh:
        saved = json.loads(store.read_text(encoding="utf-8"))
        return read_outline(saved["summary"], lang), saved["pages"]
    suffix = "" if lang == "en" else f"/{lang}"
    summary = wiki.page(f"Manual:Summary{suffix}")["text"]
    outline = read_outline(summary, lang)
    pages = {key: wiki.page(title) for _, chapters in outline for title, key in chapters}
    store.write_text(json.dumps({"summary": summary, "pages": pages}), encoding="utf-8")
    return outline, pages


def chapter_title(page):
    title = BeautifulSoup(page["displaytitle"], "lxml").get_text()
    title = re.sub(r"^[^:]+:\s*", "", title).strip()
    return title[:1].upper() + title[1:]


def clean(wiki, page, number):
    """Return a chapter's content, with local images and unique ids."""
    soup = BeautifulSoup(page["text"], "lxml")
    content = soup.select_one(".mw-parser-output")
    for comment in content.find_all(string=lambda text: isinstance(text, Comment)):
        comment.extract()
    for element in content.select("script, style, .docnav, .NavFrame, .manualtoc, "
                                  ".mw-pt-languages, .noprint, .toc, .mw-editsection"):
        element.decompose()
    for link in content.select("a.mw-file-description, a.new"):
        link.unwrap()
    for element in content.find_all(id=True):
        element["id"] = f"c{number}-{element['id']}"
    for img in content.find_all("img"):
        path = wiki.image(img)
        if path is None:
            img.decompose()
            continue
        width, height = float(img.get("width", 0)), float(img.get("height", 0))
        img.attrs = {"src": path.resolve().as_uri(), "alt": img.get("alt", "")}
        if width and height:
            scale = min(1, MAX_WIDTH / width, MAX_HEIGHT / height)
            width, height = round(width * scale), round(height * scale)
            img["width"], img["height"] = str(width), str(height)
            img["style"] = f"width:{width}px;height:{height}px"
            if width > 200:
                img["class"] = "big"
    for paragraph in content.find_all("p"):
        if not paragraph.get_text(strip=True) and not paragraph.find("img"):
            paragraph.decompose()
    return content


def rasterize(wiki, contents, limit):
    """Embed SVG images up to a size as PNG, at four times their size on the page.

    As vectors, their translucent gradients take Poppler up to 16 seconds on
    a page full of icons.
    """
    from weasyprint import HTML
    icons = {}
    for content in contents:
        for img in content.find_all("img", width=True, height=True):
            width, height = int(img["width"]), int(img["height"])
            if img["src"].endswith(".svg") and max(width, height) <= limit:
                stem = Path(urllib.parse.urlparse(img["src"]).path).stem
                icon = wiki.images / f"{stem}-{width}x{height}"
                icons[icon] = (img["src"], width, height)
                img["src"] = icon.resolve().as_uri() + ".png"

    todo = [icon for icon in icons if not Path(f"{icon}.png").exists()]
    for icon in todo:  # WeasyPrint isn't thread-safe
        source, width, height = icons[icon]
        HTML(string=f"<style>@page {{ size: {width}px {height}px; margin: 0 }} body {{ margin: 0 }}"
                    f"img {{ display: block; width: {width}px; height: {height}px }}</style>"
                    f'<img src="{source}">').write_pdf(f"{icon}.pdf")

    def convert(icon):
        subprocess.run(["pdftocairo", "-png", "-transp", "-singlefile", "-r", "384", f"{icon}.pdf", str(icon)],
                       check=True, timeout=60)
        Path(f"{icon}.pdf").unlink()

    with ThreadPoolExecutor() as pool:
        list(pool.map(convert, todo))


def link_chapters(wiki, contents, numbers, lang):
    """Point links between chapters inside the book, and the rest at the wiki."""
    ids = {n: {e["id"] for e in c.find_all(id=True)} for n, c in contents.items()}
    for number, content in contents.items():
        for link in content.find_all("a"):
            href = link.get("href")
            if not href:
                link.unwrap()
                continue
            target, fragment = (split_link(href, lang) or (None, "")) if href[0] != "#" else (None, href[1:])
            if href[0] == "#":
                chapter = number
            elif target in numbers:
                chapter = numbers[target]
            else:
                if target:
                    wiki.problems.append(f"chapter {number}: link to {target}, not in the outline")
                link["href"] = urllib.parse.urljoin(BASE, href)
                continue
            link["href"] = find_id(ids, chapter, fragment)


def find_id(ids, chapter, fragment):
    """Return the link to a section, or to its chapter if it isn't there."""
    # Old links encode characters as .27 instead of %27.
    decoded = re.sub(r"(?:\.[0-9A-F]{2})+", lambda m: bytes.fromhex(m[0].replace(".", ""))
                     .decode("utf-8", "replace"), fragment)
    for name in (fragment, decoded):
        for candidate in ids[chapter]:
            if name and candidate.casefold() == f"c{chapter}-{name}".casefold():
                return f"#{candidate}"
    return f"#chapter-{chapter}"


def build(wiki, lang, refresh):
    outline, pages = load(wiki, lang, refresh)
    numbers = {key: n for n, key in enumerate(pages, 1)}
    contents = {numbers[key]: clean(wiki, page, numbers[key]) for key, page in pages.items()}
    link_chapters(wiki, contents, numbers, lang)
    rasterize(wiki, contents.values(), ICON_SIZE)

    def chapter(key):
        content = contents[numbers[key]]
        sections = []
        for heading in content.find_all("h3"):
            anchor = heading if heading.get("id") else heading.find(id=True)
            if anchor:
                sections.append((anchor["id"], heading.get_text(" ", strip=True)))
        return Chapter(numbers[key], chapter_title(pages[key]), sections, content)

    return Book(
        lang=lang,
        labels=LABELS.get(lang, LABELS["en"]),
        parts=[(part, [chapter(key) for _, key in chapters]) for part, chapters in outline],
        logo=wiki.image({"src": "/images/0/06/Freecad.svg"}),
        online=BASE + "Manual:Introduction" + ("" if lang == "en" else f"/{lang}"),
        date=datetime.date.today().isoformat())


def cover(book):
    logo = f'<img src="{book.logo.resolve().as_uri()}" alt="">' if book.logo else ""
    return (f'<div class="cover">{logo}<h1>{book.labels["title"]}</h1>'
            f'<p>{book.labels["edition"].format(date=book.date)}</p><p class="credit">{book.labels["credit"]}'
            f'<br>{book.labels["online"]} <a href="{book.online}">{book.online}</a></p></div>')


def write_pdf(wiki, book, out):
    from weasyprint import HTML, default_url_fetcher
    toc, body = [], []
    for part, chapters in book.parts:
        if part:
            toc.append(f'<li class="part-name">{html.escape(part)}<ul>')
            body.append(f'<div class="part"><h1>{html.escape(part)}</h1></div>')
        for number, title, sections, content in chapters:
            title = html.escape(title)
            rows = "".join(f'<li><a href="#{html.escape(anchor)}">{html.escape(name)}</a></li>'
                           for anchor, name in sections)
            nested = f"<ul>{rows}</ul>" if rows else ""
            weight = "normal" if part else "bold"
            toc.append(f'<li style="font-weight:{weight}"><a href="#chapter-{number}">{title}</a>{nested}</li>')
            body.append(f'<section class="chapter{"" if part else " top"}" id="chapter-{number}">'
                        f"<h1>{title}</h1>{content}</section>")
        if part:
            toc.append("</ul></li>")
    document = (f'<!doctype html><html lang="{book.lang}"><head><meta charset="utf-8">'
                f'<title>{book.labels["title"]}</title>'
                f'<meta name="author" content="Yorik van Havre and the FreeCAD community">'
                f'<style>{CSS}</style></head><body>{cover(book)}'
                f'<div class="contents"><h1>{book.labels["contents"]}</h1><ul>{"".join(toc)}</ul></div>'
                f'{"".join(body)}</body></html>')

    allowed = wiki.images.resolve().as_uri() + "/"

    def cached_only(url, *rest, **options):
        if not url.startswith(allowed):
            raise ValueError(f"refused: {url}")
        return default_url_fetcher(url, *rest, **options)

    HTML(string=document, url_fetcher=cached_only).write_pdf(
        out, optimize_images=True, jpeg_quality=85, dpi=300)


def epub_content(chapter, images):
    """Return a chapter as XHTML for the EPUB, and add its images to images."""
    content = copy.copy(chapter.content)
    for meta in content.find_all("meta"):
        meta.decompose()
    for element in content.find_all(True):
        if element.name == "img":
            path = Path(urllib.parse.unquote(urllib.parse.urlparse(element["src"]).path))
            images[path.name] = path
            element["src"] = f"img/{path.name}"
            if element.get("class") == "big":
                del element["style"]
            elif element.get("width"):  # in em, so that icons grow with the text
                element["style"] = f"width:{int(element['width']) / 15:.2f}em"
        elif element.get("style"):
            del element["style"]
        elif element.name == "a" and element["href"].startswith("#"):
            anchor = element["href"][1:]
            number = re.match(r"(?:c|chapter-)(\d+)", anchor)[1]
            element["href"] = f"chapter-{number}.xhtml" + ("" if anchor.startswith("chapter-") else f"#{anchor}")
        element.attrs = {name: value for name, value in element.attrs.items() if name in EPUB_ATTRIBUTES}
    content.attrs = {}
    return content.decode(formatter="minimal")


def cover_image(book, folder):
    """Draw the EPUB's cover, 1600 by 2400 pixels."""
    from weasyprint import HTML
    stem = folder / f"cover-{book.lang}"
    HTML(string=f"<style>@page {{ size: 400px 600px; margin: 0 }} body {{ font-family: 'DejaVu Sans'; margin: 0;"
                f"text-align: center }} img {{ width: 150px; margin-top: 130px }} h1 {{ font-size: 36px }}</style>"
                f'<img src="{book.logo.resolve().as_uri()}"><h1>{book.labels["title"]}</h1><p>{book.date}</p>'
         ).write_pdf(f"{stem}.pdf")
    subprocess.run(["pdftocairo", "-jpeg", "-singlefile", "-r", "384", f"{stem}.pdf", str(stem)],
                   check=True, timeout=60)
    return Path(f"{stem}.jpg")


def write_epub(wiki, book, out):
    """Write an EPUB 3, with the EPUB 2 table of contents older readers need."""
    rasterize(wiki, [chapter.content for _, chapters in book.parts for chapter in chapters], MAX_WIDTH)
    title = html.escape(book.labels["title"])
    identifier = uuid.uuid5(uuid.NAMESPACE_URL, book.online).urn

    def xhtml(name, body):
        return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
                '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" '
                f'lang="{book.lang}" xml:lang="{book.lang}"><head><title>{name}</title>'
                f'<link rel="stylesheet" type="text/css" href="style.css"/></head><body>{body}</body></html>')

    images = {}
    credit = cover(book).split("</h1>", 1)[1].removesuffix("</div>").replace("<br>", "<br/>")
    documents = {
        "cover.xhtml": xhtml(title, '<div class="cover"><img src="img/cover.jpg" alt=""/></div>'),
        "title.xhtml": xhtml(title, f'<div class="title"><h1>{title}</h1>{credit}</div>')}
    nav, points = [], []

    def point(name, target, children=""):
        points.append(None)  # only counts, for playOrder
        return (f'<navPoint id="p{len(points)}" playOrder="{{order}}"><navLabel><text>{name}</text></navLabel>'
                f'<content src="{target}"/>{children}</navPoint>')

    ncx = []
    for index, (part, chapters) in enumerate(book.parts):
        nav_rows, ncx_rows = [], []
        if part:
            documents[f"part-{index}.xhtml"] = xhtml(html.escape(part),
                                                     f'<div class="part"><h1>{html.escape(part)}</h1></div>')
        for chapter in chapters:
            name, file = html.escape(chapter.title), f"chapter-{chapter.number}.xhtml"
            documents[file] = xhtml(name, f"<h1>{name}</h1>{epub_content(chapter, images)}")
            sections = [(html.escape(text), html.escape(f"{file}#{anchor}")) for anchor, text in chapter.sections]
            rows = "".join(f'<li><a href="{target}">{text}</a></li>' for text, target in sections)
            nav_rows.append(f'<li><a href="{file}">{name}</a>{f"<ol>{rows}</ol>" if rows else ""}</li>')
            ncx_rows.append(point(name, file, "".join(point(*section) for section in sections)))
        if part:
            file = f"part-{index}.xhtml"
            nav.append(f'<li><a href="{file}">{html.escape(part)}</a><ol>{"".join(nav_rows)}</ol></li>')
            ncx.append(point(html.escape(part), file, "".join(ncx_rows)))
        else:
            nav += nav_rows
            ncx += ncx_rows
    # playOrder follows the reading order, which is the order in the text.
    ncx = "".join(ncx)
    for order in range(1, len(points) + 1):
        ncx = ncx.replace("{order}", str(order), 1)

    contents = html.escape(book.labels["contents"])
    spine = list(documents)
    documents["nav.xhtml"] = xhtml(contents, f'<nav epub:type="toc"><h1>{contents}</h1><ol>{"".join(nav)}</ol></nav>')
    spine.insert(2, "nav.xhtml")
    documents["toc.ncx"] = ('<?xml version="1.0" encoding="utf-8"?>\n'
                            '<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head>'
                            f'<meta name="dtb:uid" content="{identifier}"/></head><docTitle><text>{title}</text>'
                            f"</docTitle><navMap>{ncx}</navMap></ncx>")
    documents["style.css"] = EPUB_CSS
    images["cover.jpg"] = cover_image(book, wiki.cache)

    types = {".xhtml": "application/xhtml+xml", ".ncx": "application/x-dtbncx+xml", ".css": "text/css",
             ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif",
             ".svg": "image/svg+xml", ".webp": "image/webp"}
    ids = {name: f"i{n}" for n, name in enumerate([*documents, *(f"img/{name}" for name in images)])}
    properties = {"nav.xhtml": ' properties="nav"', "img/cover.jpg": ' properties="cover-image"'}
    manifest = "".join(f'<item id="{id_}" href="{name}" media-type="{types[Path(name).suffix]}"'
                       f'{properties.get(name, "")}/>' for name, id_ in ids.items())
    modified = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    documents["content.opf"] = (
        '<?xml version="1.0" encoding="utf-8"?>\n<package xmlns="http://www.idpf.org/2007/opf" version="3.0" '
        'unique-identifier="uid"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
        f'<dc:identifier id="uid">{identifier}</dc:identifier><dc:title>{title}</dc:title>'
        f"<dc:language>{book.lang}</dc:language><dc:creator>Yorik van Havre</dc:creator>"
        f"<dc:contributor>FreeCAD community</dc:contributor><dc:date>{book.date}</dc:date>"
        f'<dc:source>{book.online}</dc:source><dc:rights>{html.escape(book.labels["credit"])}</dc:rights>'
        f'<meta property="dcterms:modified">{modified}</meta><meta name="cover" content="{ids["img/cover.jpg"]}"/>'
        f'</metadata><manifest>{manifest}</manifest><spine toc="{ids["toc.ncx"]}">'
        + "".join(f'<itemref idref="{ids[name]}"/>' for name in spine) + "</spine></package>")

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        # The format wants this file first and uncompressed.
        archive.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
        archive.writestr("META-INF/container.xml",
                         '<?xml version="1.0"?><container version="1.0" '
                         'xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile '
                         'full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>'
                         "</rootfiles></container>")
        for name, text in documents.items():
            archive.writestr(f"OEBPS/{name}", text)
        for name, path in images.items():
            archive.write(path, f"OEBPS/img/{name}", zipfile.ZIP_STORED)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--lang", default="en")
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True, nargs="+", help="files to write, .pdf or .epub")
    parser.add_argument("--refresh", action="store_true", help="fetch the chapters again")
    args = parser.parse_args()

    writers = {".pdf": write_pdf, ".epub": write_epub}
    if any(out.suffix not in writers for out in args.out):
        parser.error("--out takes .pdf and .epub files")

    wiki = Wiki(args.cache)
    book = build(wiki, args.lang, args.refresh)
    if any("freecadweb" in str(chapter.content) for _, chapters in book.parts for chapter in chapters):
        wiki.problems.append("the text still mentions freecadweb")
    # The PDF comes first: the EPUB turns the remaining SVG images into PNG.
    for out in sorted(args.out, key=lambda path: path.suffix, reverse=True):
        writers[out.suffix](wiki, book, out)
        print(f"{out}: {out.stat().st_size / 1e6:.1f} MB")
    for problem in wiki.problems:
        print("warning:", problem, file=sys.stderr)


if __name__ == "__main__":
    main()
