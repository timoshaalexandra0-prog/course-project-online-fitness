import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.utaut2 import load_raw

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'demographics'

AGE_ORDER = ['Under 18', '18–24', '25–34', '35–44', '45–54', '55 and older']
AGE_RU = {'Under 18': '< 18', '18–24': '18–24', '25–34': '25–34',
          '35–44': '35–44', '45–54': '45–54', '55 and older': '> 55'}


def main():
    df = load_raw()
    counts = df['What is your age?'].value_counts().reindex(AGE_ORDER).fillna(0).astype(int)
    labels = [AGE_RU[a] for a in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'age.png')


if __name__ == '__main__':
    main()
