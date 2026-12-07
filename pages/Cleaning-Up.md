SpaceSharp deletes files to the **Windows Recycle Bin**, after you confirm, so a mistake is one Restore away. Two things skip the bin, and both say so before they run: **empty folders**, which have nothing in them to restore, and **Delete permanently**, on the right-click menu and in the [basket](Basket), which exists first of all for the folders Explorer cannot open. What the operating system needs is not deleted at all; see [What is protected](#what-is-protected).

## Ways to delete

- Select boxes on the map and press **Del**, or right-click › **Move to Recycle Bin**.
- Filter, **Ctrl+A** to select every match, **Del**.
- Collect things in the **basket** first, by dragging them onto it or with right-click › **Add to basket**, and delete from there when the list is right ([Basket](Basket)).
- Insights › Safe to clear: tick rows, **Recycle checked**.
- Insights › Safe to clear › Recycle Bin › **Empty** empties the bin through Windows. It asks first and says how much is in it, because that one is final: the bin is what it empties.
- Insights › Duplicates › **Find duplicates…**: tick the copies you do not want, **Move checked to Recycle Bin** ([Duplicates and empty folders](Duplicates-and-Empty-Folders)).
- Insights › Small and empty › **Review empty folders…**: the folders with nothing in them, deleted directly since there is nothing to restore; only the folders that are plainly yours are listed or ticked by default ([Duplicates and empty folders](Duplicates-and-Empty-Folders#empty-folders)).
- Right-click › **Delete permanently**, and Insights › Deep and long › **Delete the repeats**: see below.

Settings › Behavior › Confirm before moving to the Recycle Bin turns the confirmation off if you prefer; the bin is still where things go. One case always asks, setting or not: when something you selected sits inside Windows, Program Files, ProgramData, AppData or a game or build folder. The question then says how many of the items do, and that a program which needs them stops working until they are put back. The Safe to clear row is the exception the other way: its places are caches and temp folders picked by name, so it does not warn about the AppData they live in.

The question lists what goes: a row per item with its name, folder and size, largest first, the three largest shown and the rest behind a "Show the other n" link. Hover a row for the full path.

## What happens

1. Before a file is sent, its size and last-write time are checked against what the scan recorded. A file that changed since the scan, or a path that now names a different file, is left alone and listed in the result so you can scan again and decide. Folders are sent as they are.
2. Windows moves the items to the Recycle Bin, two hundred at a time. A panel in the map's corner counts them off, with a **Stop** button that ends it between batches and keeps what was already moved. Anything protected is skipped and named in the result, and the rest goes ahead. Other files Windows itself will not let go of give an error, not a deletion.
3. The map updates without a rescan: the boxes disappear, their parents shrink, and the free-space block grows. The side panel and Insights follow.

## What is protected

SpaceSharp refuses to delete what the operating system needs, everywhere something can be deleted: the map's right-click deletes, the basket, the duplicates window, the empty folder list and Insights. On Windows that is the Windows folder, the page, hibernation and boot files in a drive's root, System Volume Information, the Recycle Bin's own folder, the recovery and boot folders, the Store apps' program folder and the registry files in each user profile.

The folders that hold everything else are protected as folders, while their contents are not: Program Files, ProgramData, Users, each profile, AppData, and Desktop, Documents, Downloads, Pictures, Music and Videos themselves. A folder that contains something protected is protected too. What Insights offers to clear on purpose, such as the temporary files and the update downloads inside the Windows folder, still clears.

## Deleting what Explorer cannot

A bad extraction or a junction can leave a folder nested inside itself a few hundred levels deep, with a path thousands of characters long. Explorer crashes when you open it, and neither Explorer nor the Recycle Bin can delete it. Since 2.6, SpaceSharp can:

- **Right-click › Delete permanently** deletes the selection for good. It uses long-path names, walks the tree without recursion and removes it bottom up, read-only files included, with junctions removed as links rather than followed. It asks first, the dialog says that it cannot be undone, and if anything selected sits in a program folder it says so and that there is no bin to put it back from. The same corner panel shows progress, and **Stop** ends it between items.
- The **Deep and long** row in Insights recognizes a folder that repeats inside itself, says what repeats and how many times, and offers **Delete the repeats**, which keeps the first copy and removes the nested ones.

Use it for that. For anything a Recycle Bin can hold, use the Recycle Bin.

## What SpaceSharp will not do

- Delete what the system needs, whatever way the request arrives.
- Touch `hiberfil.sys`, `pagefile.sys` or `swapfile.sys`. Safe to clear explains how to free them with `powercfg` and the paging settings instead.
- Delete anything it found on its own. Safe to clear, the duplicate finder and the empty folder list only *suggest*; nothing moves until you tick and press.
- Tick a program's folder for you. The empty folder list hides the folders inside Windows, Program Files, ProgramData, AppData and game folders by default, and warns when you tick one.
- Delete a file Windows itself needs. The app runs as administrator, so Windows would let it; the list of protected system files is what stops it.

## Good habits

- Look before you empty: **Show** on a Safe to clear row selects its places on the map.
- Duplicates: keep the copy in the place you would look for it, which is not always the first or the newest. The sets show each copy's folder for that reason.
- Browser caches: close the browser first, or pages reload slower for a while.
- Package caches (npm, NuGet, pip and the rest) come back the next time a build needs them; that is their job.
- Windows.old removes itself ten days after a feature update. If it is still there, it is because you went back and forth; it is safe to recycle unless you plan to roll back.
