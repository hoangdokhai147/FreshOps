.PHONY: setup data test test-data lint format

setup:  ## Cài môi trường (Python 3.12 + dependencies) và git hooks
	uv sync
	uv run pre-commit install

data:  ## Tải FreshRetailNet-50K về data/raw/
	uv run python -m freshops.data.download

test:  ## Test nhanh, không cần dữ liệu (giống CI)
	uv run pytest -m "not data"

test-data:  ## Test kiểm tra chất lượng dữ liệu trên toàn bộ dữ liệu thật
	uv run pytest -m data

lint:
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff check --fix .
	uv run ruff format .
