"""Invoice and report export file retrieval service."""
import os
from pathlib import Path
from typing import List, Optional

DEFAULT_EXPORTS_DIR = Path(__file__).resolve().parent.parent.parent / "data" / "exports"


def list_available_exports(base_dir: Optional[Path] = None) -> List[str]:
    """List exportable filenames inside the export directory."""
    target_dir = Path(base_dir) if base_dir is not None else DEFAULT_EXPORTS_DIR
    if not target_dir.exists():
        return []
    return sorted(p.name for p in target_dir.iterdir() if p.is_file())


def get_export_file_path(filename: str, base_dir: Optional[Path] = None) -> Path:
    """Resolve an export file path within the export directory."""
    target_dir = Path(base_dir) if base_dir is not None else DEFAULT_EXPORTS_DIR
    file_path = Path(os.path.join(str(target_dir), filename))
    if not file_path.exists() or not file_path.is_file():
        raise FileNotFoundError(f"Export file not found: {filename}")
    return file_path


def read_export_file(filename: str, base_dir: Optional[Path] = None) -> str:
    """Read and return the text contents of an export file."""
    path = get_export_file_path(filename, base_dir=base_dir)
    return path.read_text(encoding="utf-8")
