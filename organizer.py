from pathlib import Path


def list_files(folder):
    return [file for file in folder.iterdir() if file.is_file()]

def count_by_extension(files):
    counter = {}
    for file in files:
        counter[file.suffix] = counter.get(file.suffix, 0) + 1
    return counter

if __name__ == "__main__":
    folder = Path("test_folder")
    files = list_files(folder)
    for file in files:
        print(file.name, file.suffix)
    print(count_by_extension(files))