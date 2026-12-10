# Contributing to the docs

Thank you for helping. Small fixes need no ceremony: use **Suggest an edit** on the page, or edit the file under `pages/` and open a pull request. This page is for anything larger.

## How the pages fit together

| File in `pages/` | What it is |
|---|---|
| `Home.md` | The front page |
| `_Sidebar.md` | The navigation on every page, and the order of the pages. **Add a line here when you add a page**; a page that is not listed is not built. |
| `_Footer.md` | The line at the bottom of every page; says which version the docs describe |
| `Page-Name.md` | One page. The file name is the title with hyphens for spaces; `Settings-Reference.md` shows as "Settings Reference" and is linked as `[Settings reference](Settings-Reference)`. |
| `images/` | Screenshots, referenced as `images/name.png` |

Links between pages use the file name without `.md`: `[The filter](The-Filter)`. Links to a heading add the heading in lowercase with hyphens: `[Changes](Changes#filters)`.

## Writing rules

- **One page answers one question.** If a page needs a second "## Overview" halfway down, it is two pages.
- **Describe the app as it is**, in the present tense, in the words the app itself uses (Safe to clear, Changes, Color by). Version history belongs in the changelog; a page may say "since 2.5" when it helps.
- **American English**, plain words, short sentences. Headings in sentence case.
- **Tables for reference, prose for explanation.** The Settings reference and Keyboard shortcuts pages are tables on purpose; the other pages should read as text.
- **No dashes as punctuation**; use a comma, a colon or a new sentence.
- **Screenshots come from the app**, never from a hand-cropped window. `tools/screenshots_docs.ps1` in the app's repository renders every picture these pages use on the pretend PC and writes them into the folder given with `-Out`, which is this repository's `pages/images`. Pass scene names to redo a few. The scenes themselves are the `WikiScenes` list in `SpaceSharp/MainWindow.Showcase.cs`; a new picture is a new case there, a line in the script's table, and the `<img>` on the page.

## Pages that mirror the app's code

The Settings reference, Keyboard shortcuts, Command line, Palettes and looks and Custom palettes pages mirror code in the app (`SettingsWindow.axaml.cs`, `ShortcutsWindow.cs`, `CommandLine.cs`, `Palette.cs`). When one of those changes in the app, the page changes here.

## When a release ships

1. Go through the pages that the release touched; the app's changelog lists what changed.
2. Update the version in `pages/_Footer.md`.
3. Replace the "New in" list on `pages/Home.md` with the new release's three or four headline items.
4. Render the pictures whose screens changed, from the app's repository: `.\tools\screenshots_docs.ps1 -Out <this repository>\pages\images`. Commit them with the pages.
5. Build the site (see the README) and upload it.

## The pictures

| File | Scene | Shows |
|---|---|---|
| `screenshot.png`, `shot-start.png`, `shot-filter.png`, `shot-insights.png`, `shot-changes.png`, `shot-inspect.png`, `shot-menu.png`, `shot-settings.png`, `shot-about.png`, `shot-update.png`, `shot-light.png`, `shot-duplicates.png` | the README's scenes | the same pictures the README shows |
| `colorby-top.png`, `colorby-type.png` | `wiki-colorby-top`, `wiki-colorby-type` | the Color by modes |
| `shading-sheen.png`, `shading-edges.png`, `shading-pillow.png`, `shading-layers.png`, `shading-sidelight.png`, `shading-off.png` | `wiki-shading-sheen`, `-edges`, `-pillow`, `-layers`, `-sidelight`, `-off` | the five shading looks at the settings they ship with, and the flat map |
| `zoomed.png` | `wiki-zoomed` | the map zoomed three folders down |
| `free-space.png`, `physical.png`, `classic.png` | `wiki-free-space`, `wiki-physical`, `wiki-classic` | the free-space panel, the Physical map, the Classic style |
| `filtered.png` | `wiki-filtered` | a filtered map without the drawer |
| `palette-picker.png`, `palettes.png`, `palette-editor.png` | `wiki-palette-picker`, `wiki-palettes`, `wiki-palette-editor` | the picker open; the sheet of all 24 palettes (drawn by the app, not a window capture); the palette editor |
| `shortcuts.png` | `wiki-shortcuts` | the Shortcuts window |
| `shot-statistics.png` | `statistics` | the Statistics view of the pretend drive |
| `shot-tree.png` | `tree` | the Tree view of the pretend drive, two folders open |
| `changes-everything.png` | `wiki-changes-everything` | Changes with Everything shown, sorted by size now, two folders open |
| `inspect-selection.png`, `inspect-file.png` | `wiki-inspect-selection`, `wiki-inspect-file` | Inspect for several selected files; Inspect for one file |
| `color-vision.png` | `wiki-color-vision` | the map colored by type with Color vision set to green-weak |
| `supporter.png` | `wiki-supporter` | the Supporter edition window before a key is entered |
| `achievements.png`, `achievement-toast.png` | `wiki-achievements`, `wiki-achievement-toast` | the Achievements window; a toast over the map |
| `empty-folders.png`, `duplicates.png` | `wiki-empty-folders`, `wiki-duplicates` | the two windows behind the Small and empty and Duplicates rows |
| `export.png` | `wiki-export` | the Export window on Program Files |
| `drive-report.png` | `wiki-report` | the Drive report window on the pretend drive |
| `settings-*.png` | `wiki-settings-*` | one per Settings page |
| `rtl.png` | `wiki-rtl` | the window in Arabic, mirrored (the script passes `--lang ar`) |
