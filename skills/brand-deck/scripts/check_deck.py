#!/usr/bin/env python3
"""Check a deck made from template.html. Needs Python 3.8+ and nothing else.

    python3 scripts/check_deck.py path/to/deck.html
    python3 scripts/check_deck.py template.html --template   (allows filler slides)

Exit code 0 means no errors. Warnings are things to look at, not failures.
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

TOKENS = ["bg-deep", "bg-card", "bg-elevated", "text", "muted", "muted-dim", "accent", "accent-2", "highlight"]
LABELS = ["toLight", "toDark", "slide", "hint"]
IDS = ["themeToggle", "progressBar", "slideCounter", "deckMain", "dots", "brand-logo", "brand-data"]

# (foreground, background, minimum ratio, where it shows up)
PAIRS = [
    ("text", "bg-deep", 4.5, "headings"),
    ("text", "bg-card", 4.5, "text on cards"),
    ("text", "bg-elevated", 4.5, "theme button"),
    ("muted", "bg-deep", 4.5, "lede"),
    ("muted", "bg-card", 4.5, "card lists"),
    ("muted", "bg-elevated", 4.5, "pills and code"),
    ("muted-dim", "bg-deep", 4.5, "footnotes, counter"),
    ("muted-dim", "bg-card", 4.5, "header and footer in the light theme"),
    ("accent", "bg-deep", 4.5, "links"),
    ("accent", "bg-card", 4.5, "card titles"),
    ("accent", "bg-elevated", 4.5, "in-progress pill"),
    ("accent", "tag", 4.5, "tags"),
    ("accent-2", "bg-elevated", 4.5, "done pill"),
    ("highlight", "bg-deep", 4.5, "deck name"),
    ("highlight", "bg-card", 4.5, "step numbers"),
]


def rgb(value):
    return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))


def mix(top, bottom, share):
    return tuple(a * share + b * (1 - share) for a, b in zip(top, bottom))


def luminance(color):
    channels = [c / 255 for c in color]
    channels = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.slides, self.samples, self.remote, self.literals = [], [], 0, [], []
        self.lang, self.title, self.in_title = "", "", False
        self.bare_svgs = 0

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        classes = a.get("class", "").split()
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "title" and not self.title:
            self.in_title = True
        if tag == "section" and "slide" in classes:
            self.slides.append("active" in classes)
            self.samples += "data-sample" in a
        if tag == "svg" and self.slides and "diagram" not in classes:
            self.bare_svgs += 1
        if tag in ("img", "script", "link", "iframe", "video", "source"):
            url = a.get("src") or a.get("href") or ""
            if re.match(r"(https?:)?//", url):
                self.remote.append(url)
        if self.slides:
            for name in ("style", "fill", "stroke", "stop-color"):
                if re.search(r"#[0-9a-fA-F]{3,8}\b(?!\))|\b(?:rgb|hsl)a?\(", a.get(name, "")):
                    self.literals.append(f'<{tag} {name}="{a[name]}">')

    handle_startendtag = handle_starttag

    def handle_data(self, data):
        if self.in_title:
            self.title += data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False


def block(html, element_id):
    found = re.search(rf'<(style|script) id="{element_id}"[^>]*>(.*?)</\1>', html, re.S)
    return found.group(2) if found else None


def check(path, is_template):
    errors, warnings = [], []
    html = Path(path).read_text(encoding="utf-8")
    page = Page()
    page.feed(html)

    if html.count("BRAND:START") != 1 or html.count("BRAND:END") != 1:
        errors.append("The BRAND:START and BRAND:END markers must each appear once.")
    tokens = block(html, "brand-tokens") or ""

    for theme in ("dark", "light"):
        rule = re.search(rf'\[data-theme="{theme}"\]\s*{{(.*?)}}', tokens, re.S)
        found = dict(re.findall(r"--([a-z0-9-]+):\s*(#[0-9a-fA-F]{6})\s*;", rule.group(1))) if rule else {}
        missing = [t for t in TOKENS if t not in found]
        if missing:
            errors.append(f"{theme}: missing, or not a six-digit hex color: {', '.join('--' + t for t in missing)}")
            continue
        colors = {name: rgb(value) for name, value in found.items()}
        colors["tag"] = mix(colors["accent"], colors["bg-deep"], 0.16)
        for front, back, minimum, where in PAIRS:
            ratio = contrast(colors[front], colors[back])
            if ratio < minimum:
                errors.append(f"{theme}: --{front} on {back} is {ratio:.2f}:1, needs {minimum}:1 ({where})")

    try:
        brand = json.loads(block(html, "brand-data") or "")
    except ValueError as problem:
        brand = {}
        errors.append(f"brand-data is not valid JSON: {problem}")
    if brand:
        for key in ("id", "name", "lang"):
            if not brand.get(key):
                errors.append(f'brand-data needs a value for "{key}".')
        if brand.get("defaultTheme") not in ("dark", "light"):
            errors.append('brand-data: "defaultTheme" must be "dark" or "light".')
        empty = [k for k in LABELS if not (brand.get("labels") or {}).get(k)]
        if empty:
            errors.append(f"brand-data labels missing: {', '.join(empty)}")
        if brand.get("lang") and page.lang != brand["lang"]:
            warnings.append(f'<html lang="{page.lang}"> differs from the brand language "{brand["lang"]}".')
        labels = brand.get("labels") or {}
        if not str(brand.get("lang", "")).startswith("en") and labels.get("toLight") == "Switch to light theme":
            errors.append(f'The labels are still in English, but the language is "{brand.get("lang")}".')
        if brand.get("id") == "sample-brand" and not is_template:
            errors.append('The brand is still "sample-brand".')

    for needed in IDS:
        if page.ids.count(needed) != 1:
            errors.append(f'id="{needed}" appears {page.ids.count(needed)} times, expected 1.')
    repeated = sorted({i for i in page.ids if page.ids.count(i) > 1 and i not in IDS})
    if repeated:
        errors.append(f"Repeated ids: {', '.join(repeated)}")

    if not page.slides:
        errors.append("There are no slides.")
    elif page.slides != [True] + [False] * (len(page.slides) - 1):
        errors.append('The first slide, and only that one, must have the class "active".')
    if not is_template:
        if page.samples:
            errors.append(f"{page.samples} slide(s) still marked data-sample.")
        if page.title.strip() in ("", "Deck title"):
            errors.append("The <title> is still the template's.")
        if '<span class="brand-text">Deck name</span>' in html:
            errors.append("The deck name in the header is still the template's.")

    extra = re.sub(r"url\(#[^)]*\)", "", block(html, "deck-extra") or "")
    literal = re.findall(r"#[0-9a-fA-F]{3,8}\b(?=[^{]*;)|\b(?:rgb|hsl)a?\([^)]*\)", extra)
    if literal or page.literals:
        errors.append("Colors written outside the brand block: " + ", ".join((literal + page.literals)[:5]))
    if page.bare_svgs:
        warnings.append(f'{page.bare_svgs} slide SVG(s) without class="diagram": check their fills in both themes.')

    template = Path(__file__).resolve().parent.parent / "template.html"
    if template.exists() and not is_template:
        original = template.read_text(encoding="utf-8")
        for part in ("deck-early", "deck-engine", "deck-script"):
            if block(html, part) != block(original, part):
                warnings.append(f"{part} differs from the template. Fine if that was the request.")
    for url in page.remote:
        warnings.append(f"Loads from the network: {url}")

    print(f"{path}: {len(page.slides)} slides, {len(errors)} errors, {len(warnings)} warnings")
    for line in errors:
        print("  ERROR   " + line)
    for line in warnings:
        print("  WARNING " + line)
    return not errors


if __name__ == "__main__":
    files = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not files:
        sys.exit(__doc__)
    results = [check(f, "--template" in sys.argv) for f in files]
    sys.exit(0 if all(results) else 1)
