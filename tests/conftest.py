import polars as pl
import pytest

from freshops.data.load import DATA_DIR, scan_split


@pytest.fixture(scope="session")
def train_lf() -> pl.LazyFrame:
    """LazyFrame của split train. Test dùng fixture này phải gắn `@pytest.mark.data`."""
    if not (DATA_DIR / "train.parquet").exists():
        pytest.skip("Chưa có dữ liệu; chạy `make data`.")
    return scan_split("train")
