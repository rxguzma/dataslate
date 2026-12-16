# Cam’s dataslate

Keep notes and people in `leski-winter/Dataslate/`. The app separates them by filename. It reads the text from GitHub when the player presses **Open**.

## Notes

Use `CC.EE.txt` for a vow, event, place, deal or reminder. A vow to a person stays in Notes. For example, `01.04.txt` is “Vow to Eveline Thorn”.

Choose increasing entry numbers with irregular gaps within each chapter, such as `01.04.txt`, `01.18.txt` and `01.22.txt`. A chapter can start above 01. Keep existing numbers, leave gaps open and add updates to the original note. The app sorts by chapter and entry number and hides both numbers.

## People

Use one `People-First-Last.txt` file per person. For example, `People-Eveline-Thorn.txt` has the title “Eveline Thorn (Annora Sayer)”. Keep that filename across chapters and update the same profile as Cam learns more. Include known aliases in the title so either name works in search. Keep profiles text only.

The People tab lists profiles alphabetically by title. Each tab has its own search. Only the highest numbered note sets the network location. The header shows “No network” if that location is blank or there are no numbered notes.

## Writing the files

1. Put a short title or the person’s name on line 1.
2. Put the settlement or ship name on line 2. Leave the line blank if there is no location.
3. Leave line 3 blank.
4. From line 4 on, write in Cam’s own first-person voice. Include enough detail to remember what happened, what was promised and what is still uncertain. Stick to what Cam knows. Leave out game terms, chapter numbers and GM information.

The existing ID image lives in `ID-Cam/`. The builder detects it automatically. The app also supports optional note pictures as raw PNG or JPEG base64 text in a matching `CC.EE.b64` file without a data URL prefix. Keep Chapter 1 notes text only.

## Publishing changes

Get the player’s approval for GitHub changes. Verify the saved files. Rebuild and send the HTML after changing filenames, titles, locations or the set of files. Body-only updates appear the next time the player opens the file.

```
python3 tools/build_dataslate.py --repo rxguzma/dataslate --folder leski-winter/Dataslate --name "PERSONAL DATASLATE" --owner "Cam" --out Dataslate_leski-winter.html
```
