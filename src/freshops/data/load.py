"""Đọc dữ liệu thô dưới dạng Polars LazyFrame.

Dùng LazyFrame để Polars tự tối ưu: chỉ đọc cột và dòng cần thiết khi `.collect()`.
"""

from pathlib import Path
from typing import Literal

import polars as pl

DATA_DIR = Path("data/raw/data")

Split = Literal["train", "eval"]


def scan_split(split: Split, data_dir: Path = DATA_DIR) -> pl.LazyFrame:
    """Trả về LazyFrame của split `train` (90 ngày) hoặc `eval` (7 ngày, cửa sổ chấm của paper)."""
    path = data_dir / f"{split}.parquet"
    if not path.exists():
        raise FileNotFoundError(f"Không thấy {path}. Chạy `make data` trước.")
    return pl.scan_parquet(path)
