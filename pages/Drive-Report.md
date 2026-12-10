<p align="center"><img src="images/drive-report.png" width="900" alt="The Drive report window: the report as a strip of small pages, each with a check box on its corner"></p>

A drive report is a PDF about a scan: how full the drive is, where the space sits and what could be cleared, laid out to read well on paper. It is for passing on to someone who was not at the PC, or for keeping a record of a drive on a given day.

## Making one

Right-click › More › **Drive report (PDF)…**, or **Ctrl+P** from anywhere in the app, opens the report's window for the scan on screen.

The window shows the report as a strip of small pages, the cover first. Each page is a sketch of what it holds, with a check box on its corner. Untick a page to leave it out; it fades, and the line at the bottom counts how many pages are chosen.

Under the strip:

- **Paper**: A4 or Letter.
- **Open the report when it is saved**: shows the finished PDF in the PC's PDF viewer.

**Save** asks where to put the file and writes it. The pages you chose, the paper and the open-when-saved choice are remembered for next time.

## What is in it

The first page is always there:

- **One sentence** that says how full the drive is, and a few more on where most of the space sits and what could be cleared.
- **The drive's fill** as a bar, and four figures.
- **The map**, with the large folders opened one level.
- **The largest items** as a table.

The pages after it are the ones you ticked:

| Page | Shows |
|---|---|
| Cover | A dark page in SpaceSharp's look with the drive's name and the date. On by default; untick it to save ink. |
| File types | The space by kind of file, and the biggest extensions. |
| Ages | The files by when they last changed. |
| Largest files | The biggest files, each with its folder. |
| Cleanup | What is usually safe to clear, with the drive before and after. |
| Changes | What grew and what left since the compared scan. Offered when a comparison is loaded ([Changes](Changes)). |
| Notes | Your notes on the scan's folders and files. Offered when the scan has notes ([Notes](Notes)). |

A folder scan gets a folder report: the same pages without the drive's fill.

## How it looks

- **White with near-black text**, whatever theme the app is in, so it prints as it looks on screen.
- **The map is drawn in Earth**, the light theme's default palette. Amber is used as a fill and never as text.
- **Always in English**, so a report sent to someone else reads the same on their PC.
- **Small and sharp**: the pages are vectors with the fonts embedded, so the file stays small, is sharp at any zoom, and its text can be selected and searched.
- **Names in other scripts**, Japanese or Cyrillic for instance, are set in a system font that has the letters.

## Report or export?

The report is for reading. For a table to sort or calculate with, use [Exporting](Exporting), which writes the same scan as CSV or TSV. For a picture of the map alone, use **Snapshot** ([Navigating](Navigating)).
