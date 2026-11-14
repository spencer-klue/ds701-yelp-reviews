"""Shared data loading for the DS701 final project (Yelp reviews).

Every notebook loads data through this module so the whole team works from
the same file.
"""

from pathlib import Path
from urllib.request import urlopen

import pandas as pd

SEED = 42

DATA_URL = "https://tools4ds.github.io/ds701/data/review.json"
FILE_NAME = "review.json"

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"
DATA_PATH = DATA_DIR / FILE_NAME


def download_data(force: bool = False) -> Path:
    """Download review.json into data/.

    Skips the download if the file is already present (unless force=True).
    """
    if DATA_PATH.exists() and not force:
        return DATA_PATH

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with urlopen(DATA_URL, timeout=60) as resp:
        DATA_PATH.write_bytes(resp.read())
    return DATA_PATH


def load_raw() -> pd.DataFrame:
    """Load review.json (one JSON record per line) as a DataFrame."""
    return pd.read_json(download_data(), lines=True)
