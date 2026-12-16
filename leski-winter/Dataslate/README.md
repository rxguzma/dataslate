# Dataslate: GM guide

This folder holds the character's personal dataslate entries. The read-only app shows the list of titles built into it. When the player presses **Open** on a title, the app downloads that entry (and its picture, if any).

## Files
- `NNN.txt`: one entry per file, numbered in order: `001.txt`, `002.txt`, `003.txt`, ...
  - Line 1: the title.
  - Line 2: blank.
  - Line 3 onward: the note text.
- `network.txt`: one line, the Wi-Fi network name the dataslate shows (a settlement or ship name, e.g. `Scorpion`). Leave it blank for no network. The GM updates `network.txt` whenever the character enters or leaves a settlement or ship. No rebuild is needed.
- `NNN.b64`: optional picture for entry NNN. It is the PNG or JPEG stored as **raw base64 text**, with no `data:` prefix. Example: `base64 -w0 pic.png > 003.b64`.

## Writing rules
- Write every entry **in first person, in the character's own voice**, as if the character typed it into a personal device.
- No chapter numbers. No meta or game language (no dice, moves, oracles, GM notes, or "session").
- Titles are short labels the character would use, such as a person, a place, or a reminder.

## Adding an entry
1. Find the highest existing number and use the **next number in sequence**. Never reuse or renumber.
2. Write `NNN.txt` in the format above, and `NNN.b64` if there is a picture.
3. Commit them to this folder (`leski-winter/Dataslate/`).
4. The player only sees a new title after the app is **rebuilt** and the new HTML is sent to them:
   ```
   python3 tools/build_dataslate.py --repo rxguzma/dataslate --folder leski-winter/Dataslate --name "PERSONAL DATASLATE" --owner "<character>" --out Dataslate_leski-winter.html
   ```
