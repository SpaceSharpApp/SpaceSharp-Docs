<p align="center"><img src="images/shot-changes.png" width="900" alt="The Changes view"></p>

Every scan is saved, and the next scan of the same place is compared with it. **Changes**, the third view next to Map and Insights, opens with a summary of what happened between the two and keeps the full folder table one click away. **B** cycles the views while a scan is compared.

## The summary

The view opens on **Summary**.

- **One sentence**: "C: is 2.46 GB fuller than 14 hours ago", or emptier, or the same size. Under it, how much came in, how much went out, and how many files did not change.
- **The timeline**: how full the drive was at every scan you have made of it, oldest on the left. The scan you are comparing with and the one on screen are marked, with the stretch between them shaded. The sizes on the left are the chart's top and bottom; the dates under it are its first and last scan. It needs two scans to draw. A **filled** dot is a scan that is still kept whole: click it to compare with that scan. A hollow dot is one whose size is remembered but whose file is gone. Only the scan you click is read; the timeline itself never opens a scan file. A clicked dot is marked at once and a line says which scan is being read, as a large scan takes a few seconds to open.
- **Where it went**: the few folders or files that grew the most. SpaceSharp follows each change down the tree for as long as one item, or a handful, explains it, and stops at the folder where it turns into many small changes. So you read "Temp, 4,312 new" and not "Users grew". Each item has **Show on map**.
- **What left**: the same for what shrank or is gone. A gone item has no place on the map, so it has no button.
- A line under each list says how much is left in smaller changes.
- With a day or more of history, a last line says how long the free space lasts at the pace the timeline shows.

Growth and shrinkage are followed apart. A folder where one file was deleted and another arrived is on both lists, each with its own amount.

**Every change** switches to the table below. The map's **Show changes** command opens the table directly, at the folder you asked about.

## What the table shows

| Column | Meaning |
|---|---|
| Folder | The name, with a chevron for folders that open in place and a swatch for top-level folders |
| Then | Its size in the compared scan |
| Now | Its size in this scan |
| Shrank · Change · Grew | A bar from a center line: shrank to the left in blue, grew to the right in orange, scaled to the biggest top-level change. New items are amber; gone items are a dashed outline |
| Difference | Now minus then |

Three tags appear in the Folder column: **New** for files and folders that were not in the compared scan, **Gone** for ones that were and are not in this one, listed with the size they used to take, and **Not visible to this method** for the few root items only one scan method can see (`$MFT`, `$LogFile` and the other NTFS metafiles, `System Volume Information`) when a file-table scan is compared with a folder walk. Those are not a change, show no difference and stay out of the totals. That is why a folder's difference and its rows always add up.

## The header

- **"C: compared with 13 hours ago"**, and under it a picker with the compared scan's time and method. The picker switches to the previous autosave of the drive, to one of the older scans still kept of it (listed by date), to any saved scan (Compare with a saved scan…), or to none (Stop comparing).
- The scanned bytes **then → now**.
- One diverging bar for the totals: **−7.4 GB shrank · 1,180 gone** on the left, **+21.6 GB grew · 3,412 new** on the right.

## Filters and sorting

<p align="center"><img src="images/changes-everything.png" width="900" alt="The Changes view showing every row, sorted by size now, with two folders open"></p>

These belong to the table and are hidden on the summary.

- **Changed** (the default) shows only rows whose size changed plus what is new or gone. **Everything** shows every row.
- **Any size / Over 1 MB / 10 MB / 100 MB / 1 GB** hides changes smaller than that.
- Click a column header to sort by it (change, name, then or now); click again to flip the order.

## Moving around

- A folder opens in place with its chevron, **Enter**, or the **Right** arrow; **Left** closes it or goes to its parent. A folder with more than three hundred changed lines shows them a page at a time, with a "… more" line for the next page.
- **Double-click** a row, or select it and press **Show on map**, to go there on the map.
- **Export…** opens the Export window on the changed files and folders, biggest change first ([Exporting](Exporting)). Gone items have no file to point at and are not in the export.
- The footer counts what changed and how many unchanged rows are hidden.

## How comparisons happen

- After every scan, the previous autosave of the same place becomes the comparison, as long as both scans were made the same way (same scan method, same hidden-file and hard-link settings). The status bar says "compared with the scan from 13 hours ago". If the previous scan was made differently it is skipped, with a note, and the next scan of the same kind is compared.
- **Compare with a saved scan…** (right-click › Scan file, or the empty Changes view) compares the open scan with any `.sharpmap` file and opens the view. Comparing scans of different roots matches names folder by folder. Picking the open scan's own save gets a plain note that there is nothing to compare. If the two were made differently, SpaceSharp warns before comparing and the header says so while the comparison is showing, since files only one method can see would look like deletions. Comparing a scan with its own save gets you the Mirror, Mirror [achievement](Achievements) and a request for an earlier scan instead of a change report.
- Items are matched by name within each folder, so a renamed file shows as one gone and one new. A hard-linked file is matched by its real size whichever path carried it, so the two scan methods choosing different primaries does not show as change.
- The tooltip on the map and the **Since last scan** row in Insights use the same comparison.
- Deleting all saved scans in Settings closes the comparison on screen when the scan it compared with was among them.

## Changes replaced the Change color mode

Until 2.4, Color by had a fourth option, Change, that painted the map by growth. The view replaced it in 2.5; a settings file that still says Change falls back to Top folder.
