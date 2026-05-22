import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import hbar_with_counts, save_fig
from common_scripts.utaut2 import load_raw

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'demographics'


def main():
    df = load_raw()
    state_counts = df['Which state or union territory do you live in?'].value_counts()
    top_n = 6
    plot_counts = pd.concat([
        state_counts.head(top_n),
        pd.Series({'Прочие штаты': state_counts.iloc[top_n:].sum()})
    ]).sort_values(ascending=True)
    save_fig(hbar_with_counts(plot_counts.index, plot_counts.values),
             OUT / 'states.png')


if __name__ == '__main__':
    main()
