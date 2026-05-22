import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import pie_two_segments, save_fig
from common_scripts.utaut2 import load_raw

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'demographics'


def main():
    df = load_raw()
    counts = df['What is your gender?'].value_counts()
    labels = [{'Male': 'Мужчины', 'Female': 'Женщины'}.get(x, x) for x in counts.index]
    save_fig(pie_two_segments(counts.values, labels), OUT / 'gender.png')


if __name__ == '__main__':
    main()
