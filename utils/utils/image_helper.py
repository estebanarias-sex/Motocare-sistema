from pathlib import Path
import shutil
import uuid
from PIL import Image, ImageTk


BASE_DIR = Path(__file__).resolve().parent.parent
IMAGES_DIR = BASE_DIR / "assets" / "imagenes"


def save_image_to_project(source_path: str) -> str:
    """Copia una imagen a assets/imagenes/ con nombre único y devuelve su ruta relativa."""
    src = Path(source_path)
    if not src.exists() or not src.is_file():
        raise FileNotFoundError("El archivo de imagen seleccionado no existe.")

    ext = src.suffix.lower() if src.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp"} else ".png"
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    unique_name = f"img_{uuid.uuid4().hex[:10]}{ext}"
    dest = IMAGES_DIR / unique_name
    shutil.copy2(src, dest)
    return f"assets/imagenes/{unique_name}"


def load_photo_preview(relative_path: str | None, size: tuple[int, int] = (180, 140)) -> tuple[ImageTk.PhotoImage | None, str]:
    """Devuelve (PhotoImage redimensionada, estado_texto). Si no hay imagen válida, devuelve (None, 'Sin imagen')."""
    if not relative_path or not str(relative_path).strip():
        return None, "Sin imagen"

    full_path = BASE_DIR / str(relative_path).strip()
    if not full_path.exists() or not full_path.is_file():
        return None, "Sin imagen"

    try:
        with Image.open(full_path) as img:
            img_copy = img.copy()
            img_copy.thumbnail(size, Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img_copy)
            return photo, ""
    except Exception:
        return None, "Sin imagen"