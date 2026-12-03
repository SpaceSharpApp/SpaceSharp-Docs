#!/usr/bin/env python3
"""Builds docs.spacesharp.app from the pages: python3 docs.py <pages folder> <site folder> <version> <date> [brand.html]

Writes one folder with an index.html per page, the front page, 404.html, search.json and sitemap.xml.
style.css, app.js, the icons and images/ are kept by hand and are not touched, except that images/ gets
the pictures of the pages' images/ that it does not have yet.
"""
import html, json, os, re, shutil, sys
import markdown

SITE = "https://docs.spacesharp.app"
REPO = "https://github.com/SpaceSharpApp/SpaceSharp"
DOCS_REPO = "https://github.com/SpaceSharpApp/SpaceSharp-Docs"  # where the pages live; "Suggest an edit" opens a page there
BRAND = '<a class="brand" href="/"><img src="/icon.png" width="26" height="26" alt="">SpaceSharp <span>Docs</span></a>'

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="SpaceSharp docs">
<meta property="og:title" content="{og}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://docs.spacesharp.app/icon-512.png">
<meta name="theme-color" content="#0B0E13">
<meta name="color-scheme" content="dark">
<link rel="icon" href="/icon.png" type="image/png">
<link rel="apple-touch-icon" href="/icon-512.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@500;600;700&family=Instrument+Sans:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="top">
  <button class="menu" type="button" aria-label="Menu" aria-expanded="false" aria-controls="sidebar">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
  </button>
  {brand}
  <form class="search" role="search" autocomplete="off">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>
    <input type="search" id="q" placeholder="Search the docs" aria-label="Search the docs">
    <kbd>/</kbd>
    <div class="results" id="results" role="listbox" hidden></div>
  </form>
  <nav class="links" aria-label="Site">
    <a href="https://github.com/SpaceSharpApp/SpaceSharp/releases/latest">Download</a>
    <a href="https://github.com/SpaceSharpApp/SpaceSharp/blob/main/CHANGELOG.md">Changelog</a>
    <a href="https://github.com/SpaceSharpApp/SpaceSharp">GitHub</a>
    <a href="https://spacesharp.app/">spacesharp.app</a>
  </nav>
</header>
<div class="page">
  <aside class="sidebar" id="sidebar">
    <nav aria-label="Pages">
{nav}
    </nav>
  </aside>
  <main id="content">
    <article>
      {crumbs}
      {h1}
{body}
      <div class="pagers">{prev}{next}</div>
    </article>
  </main>
  <aside class="rail">
    {toc}
    <div class="meta">Describes SpaceSharp {version} · <a href="{edit}">Suggest an edit</a></div>
  </aside>
</div>
<footer class="bottom">{footer}</footer>
<script src="/analytics.js?v=2" defer></script>
<script src="/app.js" defer></script>
</body>
</html>
"""


def esc(text):
    return html.escape(text, quote=True)


def slug_of(name):
    """The address of a page: its file name in lowercase."""
    return "/" if name == "Home" else "/" + name.lower() + "/"


def anchor(text):
    """A heading's id, the way GitHub makes them: lowercase, punctuation dropped, spaces to hyphens."""
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def plain(markup):
    """The text of rendered markup, on one line."""
    text = re.sub(r"<[^>]+>", " ", markup)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


LIMIT = int(os.environ.get("LIMIT", "155"))


def shorten(text, most=156):
    """The start of a text for a description, cut at a word and ended with an ellipsis."""
    cut = text[:most]
    cut = cut[: cut.rfind(" ")] if " " in cut else cut
    return cut + "…"


def read_sidebar(source):
    """The pages in order, each with its label and group, from _Sidebar.md."""
    pages, group = [], ""
    for line in open(os.path.join(source, "_Sidebar.md"), encoding="utf-8"):
        line = line.strip()
        link = re.search(r"\[([^\]]+)\]\(([^)]+)\)", line)
        if link:
            pages.append({"label": link.group(1), "name": link.group(2), "group": group})
        elif line.startswith("**"):
            group = line.strip("*")
    return pages


def main():
    source, site, version, date = sys.argv[1:5]
    brand = open(sys.argv[5], encoding="utf-8").read().strip() if len(sys.argv) > 5 else BRAND
    pages = read_sidebar(source)
    names = {page["name"] for page in pages}

    def render(text):
        return markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])

    def links(markup):
        """Points links between pages and to pictures at their addresses on the site."""
        def page_link(match):
            target, _, fragment = match.group(1).partition("#")
            if target in names:
                return 'href="' + slug_of(target) + ("#" + fragment if fragment else "") + '"'
            return match.group(0)
        markup = re.sub(r'href="([^":/]+)"', page_link, markup)
        return re.sub(r'src="images/', 'src="/images/', markup)

    footer = links(re.sub(r"^<p>|</p>$", "", render(open(os.path.join(source, "_Footer.md"), encoding="utf-8").read().strip())))
    footer = re.sub(r"<strong>[\d.]+</strong>", "<strong>" + version + "</strong>", footer)

    def nav(current):
        rows, group = [], None
        for page in pages:
            if page["group"] != group and page["group"]:
                rows.append('<div class="nav-group">' + esc(page["group"]) + "</div>")
            group = page["group"]
            mark = ' class="current" aria-current="page"' if page["name"] == current else ""
            rows.append('<a href="' + slug_of(page["name"]) + '"' + mark + ">" + esc(page["label"]) + "</a>")
        return "\n".join(rows)

    def write(path, **parts):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as file:
            file.write(HEAD.format(brand=brand, version=version, footer=footer, **parts))

    search = []
    for index, page in enumerate(pages):
        name = page["name"]
        text = open(os.path.join(source, name + ".md"), encoding="utf-8").read()
        text = re.sub(r"\A# .*\n+", "", text)  # the page's title is written by the template
        body = links(render(text))
        heads = []

        def with_id(match):
            identity = anchor(match.group(2))
            if match.group(1) == "2":
                heads.append((identity, plain(match.group(2))))
            return "<h" + match.group(1) + ' id="' + identity + '">' + match.group(2) + "</h" + match.group(1) + ">"
        body = re.sub(r"<h([2-4])>(.*?)</h\1>", with_id, body).rstrip("\n")

        home = name == "Home"
        desc = esc(shorten(plain(body), LIMIT))
        toc = ""
        if heads:
            toc = '<div class="toc"><div class="toc-title">On this page</div>' + "".join(
                '<a href="#' + identity + '">' + html.escape(title, quote=False) + "</a>" for identity, title in heads) + "</div>"
        before = pages[index - 1] if index > 0 else None
        after = pages[index + 1] if index + 1 < len(pages) else None
        write(os.path.join(site, "index.html") if home else os.path.join(site, name.lower(), "index.html"),
              title="SpaceSharp docs" if home else esc(page["label"]) + " · SpaceSharp docs",
              og="SpaceSharp docs" if home else esc(page["label"]),
              desc=desc, url=SITE + slug_of(name), nav=nav(name),
              crumbs="" if home else '<div class="crumbs">' + esc(page["group"]) + "</div>",
              h1="" if home else "<h1>" + esc(page["label"]) + "</h1>",
              body=body, toc=toc,
              prev='<a class="pager prev" href="' + slug_of(before["name"]) + '">← ' + esc(before["label"]) + "</a>" if before else "<span></span>",
              next='<a class="pager next" href="' + slug_of(after["name"]) + '">' + esc(after["label"]) + " →</a>" if after else "<span></span>",
              edit=DOCS_REPO + "/edit/main/pages/" + name + ".md")
        search.append({"title": "Home" if home else page["label"], "url": slug_of(name), "text": plain(body)})

    write(os.path.join(site, "404.html"), title="Not found · SpaceSharp docs", og="Not found",
          desc="There is nothing at this address.", url=SITE + "/404.html", nav=nav(None), crumbs="",
          h1="<h1>That box is empty.</h1>",
          body='<p>There is nothing at this address. The <a href="/">front page</a> lists every page, and the search box knows them all.</p>',
          toc="", prev="<span></span>", next="<span></span>", edit=DOCS_REPO)

    search.sort(key=lambda entry: "/home/" if entry["url"] == "/" else entry["url"])
    with open(os.path.join(site, "search.json"), "w", encoding="utf-8", newline="\n") as file:
        json.dump(search, file, ensure_ascii=False)
    with open(os.path.join(site, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as file:
        file.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for entry in search:
            file.write("  <url><loc>" + SITE + entry["url"] + "</loc><lastmod>" + date + "</lastmod></url>\n")
        file.write("</urlset>\n")

    pictures = os.path.join(source, "images")
    os.makedirs(os.path.join(site, "images"), exist_ok=True)
    for picture in sorted(os.listdir(pictures)):
        if not os.path.exists(os.path.join(site, "images", picture)):  # the site's own pictures are the newer ones
            shutil.copy2(os.path.join(pictures, picture), os.path.join(site, "images", picture))
    print(len(pages), "pages")


main()
