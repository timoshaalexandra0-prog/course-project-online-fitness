import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import pandas as pd
from scipy import stats
from common_scripts.utils import save_table
from common_scripts.utaut2 import CONSTRUCTS, CONSTRUCT_NAMES, load_clean

OUT = ROOT / 'utaut2_analysis' / 'visualizations'


def main():
    da = load_clean()
    rows = []
    for c in CONSTRUCTS:
        w, p = stats.shapiro(da[c])
        rows.append({
            'Код': c,
            'Конструкт': CONSTRUCT_NAMES[c],
            'Shapiro-Wilk W': round(w, 4),
            'p-value': f'{p:.6f}',
            'Асимметрия': round(da[c].skew(), 3),
            'Эксцесс': round(da[c].kurtosis(), 3),
        })
    save_table(pd.DataFrame(rows), OUT / 'shapiro_wilk_test.csv')


if __name__ == '__main__':
    main()
