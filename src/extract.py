import os
from pathlib import Path
from typing import Optional
from kaggle.api.kaggle_api_extended import KaggleApi
from utils import RAW_DIR, ensure_dirs

DATASET = "lovishbansal123/sales-of-a-supermarket"
FILENAME = "supermarket_sales.csv"

def download_dataset(force: bool = False) -> Path:
    """
    Downloads the dataset via Kaggle API into data/raw/.
    If the CSV already exists and force=False, it is reused.
    Returns the path to the CSV file.
    """
    ensure_dirs()
    csv_path = RAW_DIR / FILENAME
    if csv_path.exists() and not force:
        print(f"Using existing CSV: {csv_path}")
        return csv_path

    print("Authenticating to Kaggle…")
    api = KaggleApi()
    api.authenticate()

    print(f"Downloading dataset '{DATASET}' to {RAW_DIR} …")
    api.dataset_download_files(DATASET, path=str(RAW_DIR), unzip=True)
    if not csv_path.exists():
        raise FileNotFoundError(f"Expected {FILENAME} in {RAW_DIR}, but not found after download.")
    print(f"Downloaded: {csv_path}")
    return csv_path