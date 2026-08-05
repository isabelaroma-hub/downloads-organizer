from tkinter import Tk
from tkinter.filedialog import askdirectory

root = Tk()
root.withdraw()

folder = askdirectory(title="Escolha a pasta para organizar")

print(folder)
