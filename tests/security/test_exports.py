"""Security contract tests for export file path resolution (CWE-22)."""
import pytest
from app.services.export_service import read_export_file


def test_legitimate_export_readable(tmp_path):
    """Verify legitimate invoice files inside the export directory can be read."""
    exports_dir = tmp_path / "exports"
    exports_dir.mkdir()
    invoice = exports_dir / "INV-TEST-001.txt"
    invoice.write_text("Invoice Total: $120.00", encoding="utf-8")

    content = read_export_file("INV-TEST-001.txt", base_dir=exports_dir)
    assert "Invoice Total: $120.00" in content


def test_path_traversal_blocked(tmp_path):
    """Verify requests attempting to escape the export directory are rejected."""
    exports_dir = tmp_path / "exports"
    samples_dir = tmp_path / "samples"
    exports_dir.mkdir()
    samples_dir.mkdir()

    marker = samples_dir / "marker.txt"
    marker.write_text("HARMLESS-OUTSIDE-MARKER", encoding="utf-8")

    with pytest.raises(ValueError):
        read_export_file("../samples/marker.txt", base_dir=exports_dir)
