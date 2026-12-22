# DW GKA Unarchiver

A small desktop app that finds `.gka` files inside zip archives and extracts the ones you choose into a single folder.

It copies the `.gka` files out unchanged. It does not open, parse, or convert their contents.

## Requirements

- Python 3.8 or later
- Tkinter, which is included with the standard Python installer for Windows. On Debian or Ubuntu, install it with `sudo apt install python3-tk`.

There are no other packages to install.

## Usage

1. Start the app:

   ```
   python "DW GKA Unarchiver.py"
   ```

2. Click **Select Input Folder** and choose the folder that holds your zip archives. Subfolders are searched too.
3. Click **Select Output Folder** and choose where the extracted files should go.
4. Select one or more files in the list. Use Ctrl or Shift to select several.
5. Click **Unarchive Selected GKA(s)**.

The list shows each `.gka` file with the zip it came from, sorted by filename.

## Notes

- Files are extracted directly into the output folder, without the folder structure from the zip.
- **Existing files are overwritten without warning.** If two selected files have the same name, only the last one extracted is kept.
- Zip files that are not valid archives are skipped without a message.
- Zips inside other zips are not searched.
- The original zip archives are not changed.
