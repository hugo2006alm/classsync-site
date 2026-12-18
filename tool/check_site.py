"""Validate published local links, fragments and identifiers without a server."""

from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class Links(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.urls = []
        self.ids = set()
        self.duplicates = set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        ident = values.get("id")
        if ident:
            if ident in self.ids:
                self.duplicates.add(ident)
            self.ids.add(ident)
        self.urls.extend(values[key] for key in ("href", "src") if values.get(key))


errors = []
pages = {}
for path in sorted(ROOT.rglob("*.html")):
    page = Links()
    page.feed(path.read_text(encoding="utf-8"))
    pages[path] = page
    for ident in sorted(page.duplicates):
        errors.append(f"{path.relative_to(ROOT)}: duplicate #{ident}")

for path, page in pages.items():
    for url in page.urls:
        parsed = urlsplit(url)
        if parsed.scheme or parsed.netloc:
            continue
        rel = unquote(parsed.path)
        if rel.startswith("/"):
            target = ROOT / rel.lstrip("/")
        else:
            target = path.parent / rel if rel else path
        target = target.resolve()
        if target.is_dir():
            target /= "index.html"
        if not target.is_relative_to(ROOT) or not target.is_file():
            errors.append(f"{path.relative_to(ROOT)}: {url}")
        elif parsed.fragment and target in pages and unquote(parsed.fragment) not in pages[target].ids:
            errors.append(f"{path.relative_to(ROOT)}: missing fragment {url}")

# CSS assets (including local OFL fonts) are not visible to the HTML parser.
for css in sorted((ROOT / "assets").glob("*.css")):
    for raw in re.findall(r"url\(\s*([^)]*?)\s*\)", css.read_text(encoding="utf-8")):
        url = raw.strip("'\"")
        parsed = urlsplit(url)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        target = (css.parent / unquote(parsed.path)).resolve()
        if not target.is_relative_to(ROOT) or not target.is_file():
            errors.append(f"{css.relative_to(ROOT)}: {url}")

if errors:
    raise SystemExit("Broken local references:\n" + "\n".join(errors))
print(f"Checked local links, assets and fragments in {len(pages)} HTML files.")
