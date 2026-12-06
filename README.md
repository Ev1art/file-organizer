# File Organizer

A small command-line tool that sorts the files in a folder into subfolders by file type.

## Example

Before:

```
test_folder/
├── photo.jpg
├── cat.png
├── report.pdf
├── notes.txt
├── song.mp3
├── backup.zip
├── unknown.xyz
└── old_stuff/
```

After running `python organizer.py test_folder --apply`:

```
test_folder/
├── images/
│   ├── photo.jpg
│   └── cat.png
├── documents/
│   ├── report.pdf
│   └── notes.txt
├── music/
│   └── song.mp3
├── archives/
│   └── backup.zip
├── other/
│   └── unknown.xyz
└── old_stuff/          (subfolders are not touched)
```

## Requirements

Python 3.8 or newer. No external packages: only the standard library (`pathlib`, `argparse`).

## Usage

```bash
python organizer.py <folder>            # dry run: show the plan, move nothing
python organizer.py <folder> --apply    # actually move the files
python organizer.py --help              # show help
```

The folder can be relative (`test_folder`), absolute (`C:/Users/me/Downloads`) or start with `~` (`~/Downloads`).

## Categories

| Category    | Extensions                     |
|-------------|--------------------------------|
| `images`    | .jpg, .jpeg, .png, .gif        |
| `documents` | .pdf, .txt, .docx, .xlsx       |
| `music`     | .mp3, .wav, .flac              |
| `archives`  | .zip, .rar, .7z                |
| `other`     | everything else, including files without an extension |

Extensions are matched case-insensitively, so `PHOTO.JPG` goes to `images`.

To add a new extension or category, edit the `CATEGORIES` dictionary at the top of `organizer.py`.

## Safety

- **Dry run by default.** Without `--apply` the tool only prints what it would do.
- **No overwriting.** If a file with the same name already exists in the target folder, the new one gets a numbered name: `photo_1.jpg`, `photo_2.jpg`, and so on.
- **Only files in the top level of the folder are moved.** Subfolders and their contents are left as they are.
- Don't run it on the folder that contains `organizer.py` itself: the script would move its own files. Always check the dry run first.

## Ideas for improvement

- Unit tests with `pytest`
- Load categories from a config file instead of editing the code
- An option to undo the last run
- An option to process subfolders recursively
