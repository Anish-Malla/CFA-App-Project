from __future__ import annotations

import importlib.util
import py_compile
from pathlib import Path

from utils.helpers import list_page_paths


ROOT = Path(__file__).resolve().parents[1]


def test_app_and_pages_compile() -> None:
    py_compile.compile(str(ROOT / "app.py"), doraise=True)
    for page_path in list_page_paths():
        py_compile.compile(str(ROOT / page_path), doraise=True)


def test_page_modules_are_discoverable() -> None:
    for page_path in list_page_paths():
        module_name = page_path.stem
        spec = importlib.util.spec_from_file_location(module_name, ROOT / page_path)
        assert spec is not None
        assert spec.loader is not None
