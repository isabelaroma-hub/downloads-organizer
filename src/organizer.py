from pathlib import Path
import shutil

from src.categories import get_category
from src.file_utils import get_file_extension


def organize_file(file, destination_folder):
    extension = get_file_extension(file)
    category = get_category(extension)

    destination = Path(destination_folder) / category
    destination.mkdir(parents=True, exist_ok=True)

    final_path = destination / Path(file).name

    if final_path.exists():
        print(f"{Path(file).name} já existe em {destination}")
        return

    shutil.move(file, final_path)

    print(Path(file).name, "->", category)