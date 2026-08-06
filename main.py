from tkinter import Tk
from tkinter.filedialog import askdirectory
from pathlib import Path

from src.organizer import organize_file


def main():
    while True:
        root = Tk()
        root.withdraw()

        folder = askdirectory(title="Escolha a pasta que deseja organizar")

        if not folder:
           print("Nenhuma pasta foi selecionada.")
           return

        downloads_folder = Path(folder)

        if downloads_folder.exists() and downloads_folder.is_dir():
            break

        print("O caminho informado não é uma pasta válida.")

    ignored_files = {
    "main.py",
    "README.md",
    "requirements.txt",
    ".gitignore",
    "select_folder.py",
}

files = [
    file
    for file in downloads_folder.iterdir()
    if file.is_file() and file.name not in ignored_files
]

    print("\nArquivos encontrados:")
    for file in files:
        print("-", file.name)

    confirm = input("\nDeseja organizar esses arquivos? (s/n): ").lower()

    if confirm != "s":
        print("Operação cancelada.")
        return

    count = 0

    for file in files:
        organize_file(file, downloads_folder)
        count += 1

    print(f"\n{count} arquivo(s) organizado(s) com sucesso!")

if __name__ == "__main__":
    main()
