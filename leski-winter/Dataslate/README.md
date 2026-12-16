# Dataslate: GM guide

This folder holds the character's personal dataslate entries. The read-only app shows the list of titles built into it. When the player presses **Open** on a title, the app downloads that entry (and its picture, if any).

## Files
- `CC.EE.txt`: one entry per file, named by chapter and entry: `01.01.txt`, `01.02.txt`, ... `02.01.txt`. Entries are sorted numerically by chapter, then by entry (`01.10` comes after `01.09`). The number is only used to find the files; it is never shown in the app.
  - Line 1: the title.
  - Line 2: the location: the settlement name, a ship name (e.g. `Scorpion`), or blank if the character is outside any settlement.
  - Line 3: blank.
  - Line 4 onward: the note text.
- `CC.EE.b64`: optional picture for entry CC.EE. It is the PNG or JPEG stored as **raw base64 text**, with no `data:` prefix. Example: `base64 -w0 pic.png > 01.03.b64`.
- ID card: a folder whose name starts with `ID-` (e.g. `ID-Cam/`) holding one `.b64` image; the build finds it automatically and the app shows it from the header `ID` button (no such folder hides the button).

## Network
The header shows a Wi-Fi icon with the **location of the last entry** (the highest CC.EE). If that location is blank, or there are no entries, it shows "No network".

## Writing rules
- Write every entry **in first person, in the character's own voice**, as if the character typed it into a personal device.
- No chapter numbers in the title or text. No meta or game language (no dice, moves, oracles, GM notes, or "session").
- Titles are short labels the character would use, such as a person, a place, or a reminder.

## Adding an entry
1. Within the current chapter, use the **next entry number in sequence**; a new chapter starts at `CC.01`. Never reuse or renumber.
2. Write `CC.EE.txt` in the format above, and `CC.EE.b64` if there is a picture.
3. Commit them to this folder (`leski-winter/Dataslate/`).
4. **Rebuild the app** after adding entries and send the new HTML to the player. Only then do new titles appear, and the header network follows the last entry's location:
   ```
   python3 tools/build_dataslate.py --repo rxguzma/dataslate --folder leski-winter/Dataslate --name "PERSONAL DATASLATE" --owner "<character>" --out Dataslate_leski-winter.html
   ```
