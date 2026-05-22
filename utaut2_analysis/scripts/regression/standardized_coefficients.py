import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import coefficient_lollipop, save_fig, save_table
from common_scripts.utaut2 import (
    PREDICTORS, CONSTRUCT_NAMES, load_clean, fit_ols_standardized,
)

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'regression'


def main():
    da = load_clean()
    model = fit_ols_standardized(da)
    df = pd.DataFrame({
        'Код': list(PREDICTORS),
        'Конструкт': [CONSTRUCT_NAMES[c] for c in PREDICTORS],
        'β*': model.params[1:].values.round(3),
        'p-value': model.pvalues[1:].values,
    })
    df['Значимость'] = df['p-value'].apply(
        lambda x: '***' if x < 0.001 else '**' if x < 0.01 else '*' if x < 0.05 else 'н.з.'
    )
    df['p-value'] = df['p-value'].apply(
        lambda x: f'{x:.2e}' if x < 0.001 else f'{x:.4f}'
    )
    save_table(df.sort_values('β*', ascending=False), OUT / 'standardized_coefficients.csv')

    plot = df.sort_values('β*', ascending=True)
    save_fig(coefficient_lollipop(plot['Код'], plot['β*'],
                                  significance=plot['Значимость'],
                                  x_title='Стандартизированный коэффициент β*'),
             OUT / 'standardized_coefficients.png')


if __name__ == '__main__':
    main()
