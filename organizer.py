from pathlib import Path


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


if __name__ == "__main__":
    folder = Path("test_folder")
    files = list_files(folder)
    for a, b in plan_moves(folder, files):
        print(a,"\t ->", b)