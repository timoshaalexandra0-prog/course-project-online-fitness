import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.utaut2 import load_raw

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'activity'

EXP_RU = {
    'No': 'Нет',
    'Yes, tried in the past but no longer use them': 'Пробовал, но<br>больше не использую',
    'Yes, currently use them': 'Да, использую<br>сейчас',
}


def main():
    df = load_raw()
    col = 'Have you ever used online fitness or wellness services?'
    counts = df[col].value_counts()
    labels = [EXP_RU.get(x, x) for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'experience.png')


if __name__ == '__main__':
    main()
