# dataslate

Read-only personal dataslate for tabletop characters. One folder per campaign or game:

```
<campaign>/Dataslate/     NNN.txt entries, optional NNN.b64 pictures, network.txt, README.md (GM guide)
tools/                    dataslate_template.html, build_dataslate.py
```

Example: `leski-winter/Dataslate/`.

## Start a new campaign or game
Create `<campaign>/Dataslate/` and add entries as described in that folder's README.

## Build the app
```
python3 tools/build_dataslate.py --repo rxguzma/dataslate --folder <campaign>/Dataslate --name "PERSONAL DATASLATE" --owner "<character>" --out Dataslate_<campaign>.html
```
The script lists the folder, reads each entry's title, and writes a single HTML file with the titles built in. Send that HTML to the player. Rebuild whenever entries are added, so new titles appear. The app reads entries from this public repo only when the player presses Open; it never writes anything.

## Network indicator
Each campaign folder has `network.txt`, one line with the current network name (a settlement or ship). The GM updates `network.txt` whenever the character enters or leaves a settlement or ship; leave it blank for no network.
