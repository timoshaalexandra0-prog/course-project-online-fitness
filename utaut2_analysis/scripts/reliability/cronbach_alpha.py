import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import coefficient_lollipop, save_fig, save_table
from common_scripts.utaut2 import (
    CONSTRUCTS, CONSTRUCT_NAMES, CONSTRUCT_ITEMS,
    load_clean, cronbach_alpha, interpret_alpha,
)

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'reliability'


def main():
    da = load_clean()
    rows = []
    for c in CONSTRUCTS:
        a = cronbach_alpha(da[CONSTRUCT_ITEMS[c]])
        rows.append({
            'Код': c,
            'Конструкт': CONSTRUCT_NAMES[c],
            "Cronbach's α": round(a, 3),
            'Оценка': interpret_alpha(a),
        })
    alpha_df = pd.DataFrame(rows)
    save_table(alpha_df, OUT / 'cronbach_alpha.csv')

    plot = alpha_df.sort_values("Cronbach's α", ascending=True)
    save_fig(coefficient_lollipop(plot['Код'], plot["Cronbach's α"],
                                  x_title="Cronbach's α"),
             OUT / 'cronbach_alpha.png')


if __name__ == '__main__':
    main()
