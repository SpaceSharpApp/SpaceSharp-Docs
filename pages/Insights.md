<p align="center"><img src="images/shot-insights.png" width="900" alt="The Insights view"></p>

**Insights** swaps the map for what you can do about it: space to free, copies to remove, things to fix. The numbers themselves are in [Statistics](Statistics). The Insights button in the toolbar opens it; **B** cycles Map, Tree, Insights, Statistics and Changes. Since 2.6 it is four tiles over a single column of rows that open one at a time, so the page can be read without opening anything, and every row is a click back to the map, zoomed or filtered to what the row was about.

## One topic at a time

The topics are listed down the left, each with its one number: Safe to clear 36.2 GB, Untouched for a year 142 GB, Games 118 GB and so on. Click a topic and the right side shows it in full: its number, a small bar, a line of facts, and everything it has found. One topic is always open, and the one you had open is remembered between runs. A topic with nothing to show (no games, no hard links, no long paths) is left out of the list.


**Safe to clear.** Places that are usually fine to empty, found by name only, largest first:

| Place | What is matched | Button |
|---|---|---|
| Windows.old | The folder a feature update leaves behind | Recycle |
| Recycle Bin | `$Recycle.Bin` | Empty (Windows asks first) |
| Hibernation and paging files | `hiberfil.sys`, `pagefile.sys`, `swapfile.sys` | How to (SpaceSharp never touches them) |
| Temporary files | `AppData\Local\Temp`, `Windows\Temp` | Recycle |
| Package caches | npm, pnpm, Yarn, NuGet, pip, Cargo, Gradle, Composer, Go, Maven caches | Recycle |
| Browser caches | Chrome, Edge, Firefox, Brave page caches and INetCache; passwords, history and tabs are not in them | Recycle |
| Shader caches | Steam, NVIDIA, AMD and DirectX shader caches; rebuilt on the next launch | Recycle |
| Windows Update downloads | `Windows\SoftwareDistribution\Download` | Recycle |
| Downloads, untouched for a year | Items in any user's Downloads not changed in a year | Review (selects them on the map) |

Tick the rows you want gone and press **Recycle checked**; everything goes to the Recycle Bin after the usual confirmation. **Show** selects a row's places on the map and flashes them three times so you can find them, then leaves them selected so you can look first. Under the list, two bars show the drive **now** and **after**: the amber slice of the top bar is what the ticked places take up today, the lower bar is the drive without them. Tick and untick, and the bars follow.

**Untouched for a year.** How much of the scan has not been changed for a year or more, the four age bands as a bar, and the largest such files; click one to see it on the map. **Show** filters the map to files older than a year.

**Duplicates.** Until you search, a **Find duplicates…** button; afterward the sets found and what deleting the extra copies would free ([Duplicates and empty folders](Duplicates-and-Empty-Folders)).

**Games.** Steam, Ubisoft, Epic, GOG, Xbox, EA and Riot libraries with their game counts and the biggest games.

**Media.** Images, audio and video, and the Screenshots folders.

**Developer.** `node_modules`, `.git` folders and build output (`bin` and `obj` beside a project file, `target` beside `Cargo.toml` or `pom.xml`, `.vs`, `__pycache__`, virtual environments), all of which can be rebuilt.

**Downloads.** Installers that have already been run, archives already extracted beside their folder, and the oldest file in there.

**Hard links.** What counting them once saved, and why other tools show the drive fuller than SpaceSharp does.

**Small and empty.** The cluster slack from tiny files, files under 4 KB, zero-byte files, empty folders, and folders with a single file in them. Open, each line has a **Show** that filters the map to it. **Review empty folders…** opens the list ([Duplicates and empty folders](Duplicates-and-Empty-Folders)).

**Deep and long.** The deepest folder and every path over 260 characters. A folder nested inside itself is called out with how many times it repeats and a **Delete the repeats** button ([Cleaning up](Cleaning-Up#deleting-what-explorer-cannot)).

**Since last scan.** Grew, shrank and new since the compared scan, and the biggest movers; **Open Changes** opens the [Changes](Changes) view for the whole story. Without a comparison the topic is dim and offers **Compare with a saved scan…**.

Under the open topic, a line points to [Statistics](Statistics) for the breakdowns: file types, file ages, sizes, extensions and the largest files and folders. Insights holds what you can act on; Statistics holds the numbers.

## Notes

- Insights describes the whole scan; the filter only affects the map.
- A scan whose drive is not present (a saved scan of an unplugged drive) shows the scanned bytes without the drive's free space.
- In a narrow window the list of topics sits above the open topic, not beside it.
