A scan knows how big a folder is. It does not know that the folder took two days to download, that the game in it is finished, or that the photos in it exist nowhere else. **Notes** is where you write that down, so the next time the drive is full you do not have to work it out again.

The notes are in the side panel, under the drives. The section is there once the scan has a note; a scan with none leaves the whole panel to the drives. **L** shows and hides the panel.

## Writing a note

1. Select a folder or a file on the map.
2. Right-click the item and choose **Note…**. Once the scan has a note, the side panel also has a **Write a note on the selected item** button.
3. Pick one of three tags and write a line or two. The words are optional; the tag alone is a note.

| Tag | What it says |
|---|---|
| **Keep** | Do not delete this. Deleting it asks once more |
| **Can go** | Fine to delete when you need the room |
| **Ask first** | Someone has to be asked, or something checked, before this is touched |

## What a note does

- **It comes back.** A note is tied to the item's path, not to a scan. Scan the drive again next month and the note is there.
- **It marks the map.** A noted item carries a small note icon in the tag's color: green for Keep, orange for Can go, pale amber for Ask first. On a folder it stands before the name in the title bar, on a file in the top corner. Point at the item and the hover card shows the tag and what you wrote. Boxes too small to hold the mark do not get one.
- **Keep asks twice.** Deleting something marked Keep, something inside it, or a folder that holds it, first shows the note and asks whether to delete anyway. The usual question comes after that. Putting it in the basket is not stopped; the question comes when the basket is emptied.

## The list

- The buttons at the top filter by tag, with a count on each. A tag you have not used has no button.
- Click a note's name to go to the item on the map. Hover for its full path.
- **Edit** reopens the note. **Remove** takes it away; the item itself is not touched.
- Under each note: the item's size in this scan and the day the note was written.
- **Not in this scan** means the path is gone: the item was deleted, renamed or moved. The note stays until you remove it, and comes back to life if the path does.

Only the notes on the drive or folder that is scanned are listed. A note on `D:` shows when `D:` is on screen.

## Where the notes are kept

In `%AppData%\SpaceSharp\notes.txt`, one line per note: the time, the tag, the path and your words. It is plain text, it is yours, and nothing in it leaves the PC. Deleting saved scans does not touch it.

## In Visual Studio Code

A saved scan opened with the [Visual Studio Code extension](VS-Code) shows the same notes beside its rows: the tag, your words, and on a folder how many notes are inside it. A **Note** button on each row writes, changes or removes one without leaving the editor, and SpaceSharp picks the change up when its window comes back to the front.
