import pandas as pd
from pathlib import Path
from common_scripts.utaut2 import CONSTRUCTS, CONSTRUCT_ITEMS

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / 'utaut2' / 'raw.xlsx'
CLEAN_PATH = ROOT / 'utaut2' / 'clean.csv'


def main():
    df = pd.read_excel(RAW_PATH)
    for name, items in CONSTRUCT_ITEMS.items():
        df[name] = df[items].mean(axis=1)
    da = df.dropna(subset=list(CONSTRUCTS)).copy()
    da.to_csv(CLEAN_PATH, index=False, encoding='utf-8')


if __name__ == '__main__':
    main()
