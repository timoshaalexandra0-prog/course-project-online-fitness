import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import save_table
from common_scripts.utaut2 import (
    CONSTRUCTS, CONSTRUCT_NAMES, CONSTRUCT_ITEMS,
    load_clean, alpha_if_deleted,
)

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'reliability'


def main():
    da = load_clean()
    frames = []
    for c in CONSTRUCTS:
        frames.append(alpha_if_deleted(da[CONSTRUCT_ITEMS[c]], c, CONSTRUCT_NAMES))
    table = pd.concat(frames, ignore_index=True)
    save_table(table, OUT / 'cronbach_alpha_excluding_item.csv')


if __name__ == '__main__':
    main()
