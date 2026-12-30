import pytest

from freshops.data.load import scan_split


def test_package_imports():
    import freshops.data  # noqa: F401


def test_scan_split_missing_file_has_clear_error(tmp_path):
    with pytest.raises(FileNotFoundError, match="make data"):
        scan_split("train", data_dir=tmp_path)
