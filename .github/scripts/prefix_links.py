"""Make the built site work under a subfolder such as /website.

The pages link to each other from the top of the domain (/project/...), which is
right for berkeleybop.org itself. When the site is served from a subfolder, this adds
the subfolder to those links, and asks search engines to skip the copy.
Usage: prefix_links.py SITE_FOLDER /website     (does nothing if the prefix is empty)
"""
import pathlib, re, sys

site, prefix = pathlib.Path(sys.argv[1]), (sys.argv[2] if len(sys.argv) > 2 else "").rstrip("/")
if prefix:
    attr = re.compile(r'''(\b(?:href|src|srcset|action|poster)\s*=\s*["'])/(?!/)''', re.I)
    refresh = re.compile(r'(http-equiv="refresh"[^>]*?url=)/(?!/)', re.I)
    css = re.compile(r'''(url\(\s*["']?)/(?!/)''')
    for f in site.rglob("*"):
        if f.suffix not in (".html", ".css"):
            continue
        old = f.read_text(encoding="utf-8", errors="surrogateescape")
        if f.suffix == ".css":
            new = css.sub(rf"\g<1>{prefix}/", old)
        else:
            new = refresh.sub(rf"\g<1>{prefix}/", attr.sub(rf"\g<1>{prefix}/", old))
            new = new.replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
        if new != old:
            f.write_text(new, encoding="utf-8", errors="surrogateescape")
