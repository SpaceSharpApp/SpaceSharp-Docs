The short version: SpaceSharp reads metadata about your files, writes a few files under your own profile, deletes files to the Recycle Bin (empty folders and Delete permanently excepted, both after a dialog that says so), and talks to the network only to check for updates. [SECURITY.md](https://github.com/SpaceSharpApp/SpaceSharp/blob/main/.github/SECURITY.md) in the repository is the authoritative statement and says how to report a vulnerability privately.

## Reading

File and folder metadata (names, sizes, dates, attributes) on the drives and folders you choose to scan. The fast scan reads the NTFS master file table, which is the same metadata in one place. File contents are read in one case only: the duplicate finder, when you run it, reads the files that share a size with another to compare them, and keeps only a hash while it works.

## The supporter key

A [supporter key](Supporter-Edition) is checked on your PC against a public key built into the app. Entering one makes no network request, and the app never tells anyone that a key is in use.

## Administrator rights

On Windows SpaceSharp runs as administrator, and Windows asks for permission as it starts. The rights are what the fast scan needs to read a drive's file table. Everything the app does for you then has them too: a delete reaches files Windows would otherwise refuse, and a file opened from the map opens as administrator. Decline the prompt, or start the app with `--no-elevate`, and it runs with your normal rights and walks folders.

## Writing

Only under your own profile:

| Where | What |
|---|---|
| `%AppData%\SpaceSharp\settings.json` | Settings |
| `%LocalAppData%\SpaceSharp\scans` | The last scan of each drive or folder, the one before it, and up to 22 older ones in an `older` folder, as gzip-compressed `.sharpmap` files: full paths, sizes, dates and attributes, never contents. Next to each is a small `.history` text file with one line per scan: the time, the used and free space and the file count, and no names |
| `%LocalAppData%\SpaceSharp\palettes` | Custom palettes |
| `%LocalAppData%\SpaceSharp\achievements.json` | Which achievements you have and when, and the counters a few of them need |
| `%LocalAppData%\SpaceSharp\logs` | Crash logs (the last twenty), written only on an unexpected error: the exception, stack traces, the version, the Windows version and the install kind |
| `HKEY_CURRENT_USER\Software\Classes` | The Explorer right-click entry, only if you turn it on, removed when you turn it off |

## Deleting

Only what you select and confirm, and files to the Recycle Bin. Two exceptions, each after a dialog that says so: empty folders are deleted directly, with a delete that refuses any folder holding a file, and Delete permanently, on the right-click menu and in the basket, deletes for good. What the operating system needs is refused by SpaceSharp wherever a delete starts, and the rest of the selection goes ahead ([Cleaning up](Cleaning-Up#what-is-protected)). SpaceSharp never deletes anything on its own; Safe to clear, the duplicate finder and the empty folder list suggest, you decide. The duplicate finder is the one feature that reads file contents, and only of the files you ask it to compare; it keeps nothing of them.

## Network

Installed copies ask `api.github.com` for new releases a few seconds after start and download updates from `github.com`; Settings › Behavior turns the check off. The portable exe makes no network requests at all. There is no telemetry, no analytics, no account.

## Single instance

A second launch hands its command line to the running window over a local named pipe and exits. The pipe is per user session.

## Downloads and signing

Release builds are produced by `installer/release.ps1` on the developer's PC and code-signed with a Certum certificate; the commit they come from is tagged with the version. Check a file in Properties › Digital Signatures, or in PowerShell:

```powershell
Get-AuthenticodeSignature .\SpaceSharp-win-x64.exe
```

`SHA256SUMS.txt` on every release lists each file's hash.

## Dependencies

One package: Velopack, for the installer and updater. Everything else is .NET and Windows. [THIRD-PARTY.md](https://github.com/SpaceSharpApp/SpaceSharp/blob/main/THIRD-PARTY.md) lists licenses.

## Reporting a vulnerability

Do not open a public issue. Use the repository's **Security** tab › **Report a vulnerability**. Only the latest release receives fixes.
