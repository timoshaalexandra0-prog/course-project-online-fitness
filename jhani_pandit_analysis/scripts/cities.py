import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import hbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations'


def main():
    df = load_clean()
    counts = df['Location_norm'].dropna().astype(str).str.strip().value_counts().head(10)
    counts_sorted = counts.sort_values(ascending=True)
    save_fig(hbar_with_counts(counts_sorted.index, counts_sorted.values),
             OUT / 'cities.png')


if __name__ == '__main__':
    main()
