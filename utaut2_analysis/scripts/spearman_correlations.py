import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import pandas as pd
from scipy import stats
from common_scripts.utils import coefficient_lollipop, save_fig, save_table
from common_scripts.utaut2 import PREDICTORS, CONSTRUCT_NAMES, load_clean

OUT = ROOT / 'utaut2_analysis' / 'visualizations'


def main():
    da = load_clean()
    rows = []
    for c in PREDICTORS:
        rho, p = stats.spearmanr(da[c], da['BI'])
        rows.append({
            'Код': c,
            'Конструкт': CONSTRUCT_NAMES[c],
            'ρ': round(rho, 3),
            'R²': round(rho ** 2, 3),
            'p-value': f'{p:.2e}' if p < 0.001 else f'{p:.4f}',
            'Значимость': '***' if p < 0.001 else '**' if p < 0.01 else '*' if p < 0.05 else 'н.з.',
        })
    df = pd.DataFrame(rows).sort_values('ρ', ascending=False).reset_index(drop=True)
    save_table(df, OUT / 'spearman_correlations.csv')

    plot = df.sort_values('ρ', ascending=True)
    save_fig(coefficient_lollipop(plot['Код'], plot['ρ'],
                                  significance=plot['Значимость'],
                                  x_title='ρ Спирмена'),
             OUT / 'spearman_correlations.png')


if __name__ == '__main__':
    main()
