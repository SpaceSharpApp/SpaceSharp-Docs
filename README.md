# SpaceSharp Docs

The text and pictures of [docs.spacesharp.app](https://docs.spacesharp.app/), the documentation of [SpaceSharp](https://github.com/SpaceSharpApp/SpaceSharp), a disk space map for Windows. Every page of the site is one Markdown file here.

## What is where

```
pages/            one Markdown file per page, plus _Sidebar.md (the navigation) and _Footer.md (the version line)
pages/images/     the screenshots the pages show
tools/            docs.py, which builds the site from the pages, the site's style.css, and the logo it puts in the header
CONTRIBUTING.md   the writing rules, the list of pictures and what to do when a release ships
```

`pages/Home.md` is the front page. A page's file name is its title with hyphens for spaces: `Settings-Reference.md` is the Settings reference page at `docs.spacesharp.app/settings-reference/`.

## Fixing a page

Every page of the site has a **Suggest an edit** link that opens its file here. Change the words, say what you changed in a line, and send the pull request. It goes live with the next update of the site.

Not sure how it should read? [Open an issue](https://github.com/SpaceSharpApp/SpaceSharp/issues/new?template=bug_report.yml) in the app's repository with the name of the page and what is wrong or missing. A sentence is enough.

Before a larger change, read [CONTRIBUTING.md](CONTRIBUTING.md). The short version: describe the app as it is now, in the words the app uses, in plain American English.

## Building the site

`tools/docs.py` turns the pages into the site's HTML. It needs Python 3 and the `markdown` package (`pip install markdown`).

```
python tools/docs.py pages <site folder> <version> <date> tools/docs-brand.html
```

- `<site folder>` is a copy of the site as it is on the server. The builder writes the pages, `search.json`, `sitemap.xml` and `style.css` (from `tools/style.css`) into it and leaves `app.js` and the icons alone. Pictures are copied from `pages/images` only where the site does not have them yet.
- `<version>` is the SpaceSharp version the pages describe, such as `3.0.0`.
- `<date>` is today's date, such as `2026-12-03`. It goes into the sitemap.

The site is not built or published from this repository automatically. It is built by hand and uploaded with each release of the app.

## The app

The app's code, its changelog and its issue tracker are in [SpaceSharpApp/SpaceSharp](https://github.com/SpaceSharpApp/SpaceSharp). The pictures on these pages are rendered by a script in that repository, so they always show the real app.
