import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / 'jhani_pandit' / 'raw.xlsx'
CLEAN_PATH = ROOT / 'jhani_pandit' / 'clean.csv'


def load_clean():
    return pd.read_csv(CLEAN_PATH)


def load_raw():
    return pd.read_excel(RAW_PATH)
