import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.utaut2 import load_raw

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'demographics'

INC_ORDER = ['Less than ₹15,000', '₹15,000 – ₹30,000', '₹30,001 – ₹60,000',
             '₹60,001 – ₹1,00,000', 'More than ₹1,00,000', 'Prefer not to say']
INC_RU = {'Less than ₹15,000': '< ₹15K', '₹15,000 – ₹30,000': '₹15–30K',
          '₹30,001 – ₹60,000': '₹30–60K', '₹60,001 – ₹1,00,000': '₹60K–1L',
          'More than ₹1,00,000': '> ₹1L', 'Prefer not to say': 'Не указан'}


def main():
    df = load_raw()
    counts = df['What is your approximate monthly income?'].value_counts().reindex(INC_ORDER).fillna(0).astype(int)
    labels = [INC_RU[x] for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'income.png')


if __name__ == '__main__':
    main()
