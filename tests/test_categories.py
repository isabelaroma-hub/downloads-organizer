from src.file_utils import get_file_extension
from src.categories import get_category
from src.organizer import organize_file


def test_get_file_extension():
    assert get_file_extension("foto.jpg") == ".jpg"


def test_get_category():
    assert get_category(".jpg") == "Images"
    assert get_category(".pdf") == "Documents"
    assert get_category(".mp4") == "Videos"
    assert get_category(".zip") == "Archives"


def test_organize_file(tmp_path):
    file = tmp_path / "foto.jpg"

    file.write_text("teste")

    organize_file(file, tmp_path)

    assert (tmp_path / "Images" / "foto.jpg").exists()

def test_organize_file_does_not_overwrite_existing_file(tmp_path):
    file = tmp_path / "foto.jpg"
    file.write_text("novo arquivo")

    images_folder = tmp_path / "Images"
    images_folder.mkdir()

    existing_file = images_folder / "foto.jpg"
    existing_file.write_text("arquivo original")

    organize_file(file, tmp_path)

    assert existing_file.read_text() == "arquivo original"
    assert file.exists()

