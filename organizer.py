from pathlib import Path
import argparse

CATEGORIES = {
    "images":    [".jpg", ".jpeg", ".png", ".gif"],
    "documents": [".pdf", ".txt", ".docx", ".xlsx"],
    "music":     [".mp3", ".wav", ".flac"],
    "archives":  [".zip", ".rar", ".7z"],
}

def list_files(folder):
    return [file for file in folder.iterdir() if file.is_file()]

def count_by_extension(files):
    counter = {}
    for file in files:
        counter[file.suffix] = counter.get(file.suffix, 0) + 1
    return counter

def extension_to_category():
    result = {}
    for category, extensions in CATEGORIES.items():
        for extension in extensions:
            result[extension] = category

    return result

EXTENSION_TO_CATEGORY = extension_to_category()

def get_category(file):
    return EXTENSION_TO_CATEGORY.get(file.suffix.lower(), 'other')

def plan_moves(folder, files):
    return [(file, folder / get_category(file) / file.name) for file in files]

def unique_target(target):
    candidate = target
    i = 0
    while candidate.exists():
        i += 1
        candidate = target.parent / f"{target.stem}_{i}{target.suffix}"
    return candidate

def organize(folder, dry_run=True):
    files = list_files(folder)
    plan = plan_moves(folder, files)
    new_plan = []
    for source, target in plan:
        target = unique_target(target)
        new_plan.append((source, target))
        if not dry_run:
            target.parent.mkdir(exist_ok=True)
            source.rename(target)

    return new_plan

def main():
    parser = argparse.ArgumentParser(description="Sort files into folders by type.")
    parser.add_argument("folder", help="folder to organize")
    parser.add_argument("--apply", action="store_true", help="actually move files")
    args = parser.parse_args()

    folder = Path(args.folder).expanduser() # expanduser transforms "~" to path
    if not folder.is_dir(): 
        parser.error(f"folder not found: {folder}")

    for source, target in organize(folder, dry_run=not args.apply):
        print(f"{source} -> {target}")

    if not args.apply: print("Dry run: nothing was moved. Use --apply to move files.")

if __name__ == "__main__":
    main()
    