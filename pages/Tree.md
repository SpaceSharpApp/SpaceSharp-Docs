<p align="center"><img src="images/shot-tree.png" width="900" alt="The Tree view"></p>

**Tree** is the scan as a table. Where the map shows everything at once, the tree shows one level at a time: the scanned drive or folder on the first line, what is inside it under that, and each folder opens in place when you want to see further down. It is the view to use when you think in folders and want exact figures side by side. The Tree button in the toolbar opens it; **B** cycles Map, Tree, Insights, Statistics and Changes. SpaceSharp remembers the tree as your view, so the next scan opens in it too.

## What the table shows

| Column | Meaning |
|---|---|
| Name | The folder or file, with an arrow for folders that have something to list. A lock marks a folder that could not be read in full |
| Share of parent | How much of the folder it is in this line takes up, as a bar and a percentage. The column takes the width the others leave, so the bar grows with the window. Folders are amber; files take their type's color from the palette |
| Size | Its size, in file size or size on disk, whichever the map is set to |
| Files | For a folder, the files inside it at any depth |
| Folders | For a folder, the folders inside it at any depth |
| Modified | When it last changed; a folder carries the newest change inside it |

The first line is the scan itself, so its share is 100% and its size leaves out the drive's free space.

## Opening folders

Click a folder's arrow to open it, and again to close it. A folder with more than 300 lines shows the first 300 and a line that adds the next 300.

**Open first level** opens the folders directly under the scan, so you see two levels of the drive at once. It goes no deeper, and pressing it again changes nothing: folders further down are opened one at a time, so no click can unroll a whole drive. **Close all** folds everything back to the first level.

**Files and folders** and **Folders only** choose whether files are listed beside the folders. The choice is remembered.

## Sorting

Click a column header to sort by it; click it again to flip the order. Every folder's lines are sorted the same way, each within its own folder, so the tree keeps its shape. It starts with the largest first.

## Resizing and moving columns

A thin line between two headers marks each edge that can be dragged, and it lights up when the pointer is over it. Drag it to make the column wider or narrower. Drag a header sideways to move its column; a line shows where it will land. The share column has no width of its own: it fills whatever the other columns leave, and when the window is too narrow for everything the name column gives way first.

The widths and the order are remembered. Right-click the header row and choose **Reset columns** to put them back.

## The right-click menu

Right-click a line for the same menu as the map: **Inspect**, **Show on map**, **Open**, **Show in Explorer**, **Copy path**, the duplicate and changes searches, **Add to basket** and **Move to Recycle Bin**, with **Properties**, **Copy name** and **Delete permanently** under **More**. Deletes from the tree go through the same checks as on the map, described in [Cleaning Up](Cleaning-Up). The rows that select or filter boxes on the map are left out here.

## From the map

Right-click a file or folder on the map and choose **Show in Tree view**. The view switches to Tree with the folders above the item opened, and its line selected and scrolled to. The folders you already had open stay open. With Folders only chosen, a file is shown by its folder.

## Back to the map

Double-click a line, or select it and press **Show on map**, to see it on the map: a folder becomes the view, and for a file the map zooms in on the file itself, selects it and flashes it.

| Key | Does |
|---|---|
| Up, Down | Move the selection |
| Right | Open the selected folder |
| Left | Close the selected folder, or go to the folder it is in |
| Enter | Open a closed folder; show anything else on the map |
| Delete | Move the selected line to the Recycle Bin, after the usual question |
| Ctrl+C | Copy the selected line's path |
| Ctrl+I | Inspect the selected line |
| Alt+Enter | Show its properties (Windows) |

The tree lists the whole scan. The filter belongs to the map, and is put away while the tree shows.
