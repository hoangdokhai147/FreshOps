"""Tải FreshRetailNet-50K từ Hugging Face về data/raw/.

Chạy: `make data` hoặc `uv run python -m freshops.data.download`.
"""

from pathlib import Path

from huggingface_hub import snapshot_download

REPO_ID = "Dingdong-Inc/FreshRetailNet-50K"
RAW_DIR = Path("data/raw")


def download(raw_dir: Path = RAW_DIR) -> Path:
    """Tải train.parquet và eval.parquet; bỏ qua nếu file đã có và không đổi."""
    snapshot_download(
        repo_id=REPO_ID,
        repo_type="dataset",
        local_dir=raw_dir,
        allow_patterns=["data/*.parquet"],
    )
    return raw_dir / "data"


if __name__ == "__main__":
    out = download()
    for f in sorted(out.glob("*.parquet")):
        print(f"{f}  {f.stat().st_size / 1e6:.1f} MB")
