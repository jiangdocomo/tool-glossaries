"""Install the public Cloudflare Web Analytics beacon on the published pages."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ("index.html", "excel/index.html")
SCRIPT = "https://static.cloudflareinsights.com/beacon.min.js"
ENDPOINT = "https://cloudflareinsights.com/cdn-cgi/rum"
SITE_TOKEN = "47500736fc024448a8f25da5ca56fcbf"
BEACON = (
    f'<script type="module" src="{SCRIPT}" '
    f"data-cf-beacon='{{\"token\": \"{SITE_TOKEN}\"}}'></script>"
)
CSP = re.compile(r'(<meta http-equiv="Content-Security-Policy" content=")([^"]+)(">)')


def allow_beacon(match):
    directives = []
    for directive in match[2].split("; "):
        name, *sources = directive.split()
        extra = {"script-src": SCRIPT, "connect-src": ENDPOINT}.get(name)
        if extra and extra not in sources:
            sources.append(extra)
        directives.append(" ".join((name, *sources)))
    return match[1] + "; ".join(directives) + match[3]


def with_analytics(page):
    # The query tool runs in a separate srcdoc frame. Only the outer page needs analytics.
    page = CSP.sub(allow_beacon, page, count=1)
    page = page.replace(
        '<meta name="referrer" content="no-referrer">',
        '<meta name="referrer" content="strict-origin">',
        1,
    )
    if page.count('data-cf-beacon=') > 1:
        raise ValueError("Expected at most one Cloudflare Web Analytics beacon per page.")
    if BEACON in page:
        return page
    if 'data-cf-beacon=' in page or page.count("</body>") != 1:
        raise ValueError("Unexpected existing beacon or closing body tag.")
    return page.replace("</body>", BEACON + "\n</body>", 1)


def main():
    paths = [ROOT / name for name in PAGES]
    updated = [with_analytics(path.read_text(encoding="utf-8")) for path in paths]
    for path, content in zip(paths, updated):
        path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
