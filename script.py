from pathlib import Path


def list_files(folder):
    counter = {}
    for item in folder.iterdir():
        if item.is_file():
            print(item.name, item.suffix)
            counter[item.suffix] = counter.get(item.suffix, 0) + 1
    print(counter)

if __name__ == "__main__":
    folder = Path("test_folder")
    list_files(folder)