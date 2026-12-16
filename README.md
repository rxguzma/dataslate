# dataslate

Each campaign has a read-only personal dataslate. The builder and HTML template in `tools/` work with any public campaign folder.

## Campaign files

Create `<campaign>/Dataslate/` for each campaign. See [Leski Winter’s guide](leski-winter/Dataslate/README.md) for an example.

- **Notes** use `CC.EE.txt`, with chapter and entry numbers. The app sorts them numerically and allows gaps. A note can have a matching `CC.EE.b64` picture.
- **People** use one text file per person, such as `People-Doran-Thorn.txt`. Keep the same filename across chapters. The app lists profiles alphabetically by title in a separate tab when profiles exist.
- **ID** uses one `.b64` image in a folder such as `ID-Cam/`. The builder detects the folder and adds the ID button to the header.

Both text formats use the title on line 1, the location on line 2 (or a blank line), a blank line on line 3, then the body. The header uses the location of the highest numbered note. A missing note or blank location displays “No network”. Profiles never change the header location.

## Build the app

```
python3 tools/build_dataslate.py --repo rxguzma/dataslate --folder <campaign>/Dataslate --name "PERSONAL DATASLATE" --owner "<character>" --out Dataslate_<campaign>.html
```

The builder reads the filenames, titles and locations into one HTML file. Send that file to the player. Rebuild after adding, moving or removing files or changing their headers. The app reads the latest text from GitHub when the player presses **Open**, so body edits alone need no rebuild.
