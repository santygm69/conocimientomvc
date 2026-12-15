import os
import shutil
from datetime import datetime

BASE_STORAGE_DIR = os.path.join(os.getcwd(), "storage")
REPORTES_DIR = os.path.join(BASE_STORAGE_DIR, "reportes")
FACTURAS_DIR = os.path.join(BASE_STORAGE_DIR, "facturas")
IMAGENES_DIR = os.path.join(BASE_STORAGE_DIR, "imagenes")


def ensure_storage_dirs() -> dict:
    os.makedirs(REPORTES_DIR, exist_ok=True)
    os.makedirs(FACTURAS_DIR, exist_ok=True)
    os.makedirs(IMAGENES_DIR, exist_ok=True)
    return {
        "base": BASE_STORAGE_DIR,
        "reportes": REPORTES_DIR,
        "facturas": FACTURAS_DIR,
        "imagenes": IMAGENES_DIR,
    }


def get_reportes_dir() -> str:
    os.makedirs(REPORTES_DIR, exist_ok=True)
    return REPORTES_DIR


def get_facturas_dir() -> str:
    os.makedirs(FACTURAS_DIR, exist_ok=True)
    return FACTURAS_DIR


def get_imagenes_dir() -> str:
    os.makedirs(IMAGENES_DIR, exist_ok=True)
    return IMAGENES_DIR


def save_product_image(source_path: str, prefix: str = "prenda") -> str:
    if not source_path:
        return ""
    img_dir = get_imagenes_dir()
    ext = os.path.splitext(source_path)[1].lower() or ".png"
    safe_prefix = "".join(ch if ch.isalnum() or ch in ("_", "-") else "_" for ch in (prefix or "prenda"))
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    dest_path = os.path.join(img_dir, f"{safe_prefix}_{stamp}{ext}")
    shutil.copy2(source_path, dest_path)
    return dest_path
