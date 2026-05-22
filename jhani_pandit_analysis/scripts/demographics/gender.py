import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import pie_two_segments, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'demographics'


def main():
    df = load_clean()
    counts = df['Gender'].value_counts()
    labels_ru = {'Male': 'Мужчины', 'Female': 'Женщины'}
    labels = [labels_ru.get(x, x) for x in counts.index]
    save_fig(pie_two_segments(counts.values, labels), OUT / 'gender.png')


if __name__ == '__main__':
    main()