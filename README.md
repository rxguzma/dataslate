# dataslate

Read-only personal dataslate for tabletop characters. One folder per campaign or game:

```
<campaign>/Dataslate/     CC.EE.txt entries, optional CC.EE.b64 pictures, README.md (GM guide)
tools/                    dataslate_template.html, build_dataslate.py
```

Example: `leski-winter/Dataslate/`.

Entries are named `CC.EE` by chapter and entry (`01.01.txt` is chapter 1, entry 1) and sorted numerically. Each file has the title on line 1, the location on line 2 (a settlement, a ship, or blank), a blank line, then the text.

A campaign folder may also contain one `ID-*` folder (e.g. `ID-Cam/`) with one `.b64` ID card image; the build detects it automatically and the app shows it from an `ID` button in the header.

## Network
The app header shows a Wi-Fi icon with the location of the last entry (the highest CC.EE), or "No network" if that location is blank or there are no entries.

## Start a new campaign or game
Create `<campaign>/Dataslate/` and add entries as described in that folder's README.

## Build the app
```
python3 tools/build_dataslate.py --repo rxguzma/dataslate --folder <campaign>/Dataslate --name "PERSONAL DATASLATE" --owner "<character>" --out Dataslate_<campaign>.html
```
The script lists the folder, reads each entry's title and location, and writes a single HTML file with them built in. Send that HTML to the player. Rebuild after adding entries, so new titles appear and the header network follows the last entry's location. The app reads entries from this public repo only when the player presses Open; it never writes anything.
