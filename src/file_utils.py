from pathlib import Path

def get_file_extension(file):
    return Path(file).suffix
