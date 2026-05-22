import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import save_table
from common_scripts.utaut2 import load_clean, fit_ols

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'regression'


def main():
    da = load_clean()
    model = fit_ols(da)
    df = pd.DataFrame({
        'Переменная': model.params.index,
        'B': model.params.values.round(3),
        'SE': model.bse.values.round(3),
        't': model.tvalues.values.round(3),
        'p-value': [f'{p:.2e}' if p < 0.001 else f'{p:.4f}' for p in model.pvalues.values],
    })
    df.loc[len(df)] = ['R²', round(model.rsquared, 3),
                       round(model.rsquared_adj, 3),
                       f'F = {model.fvalue:.2f}',
                       f'p = {model.f_pvalue:.2e}']
    save_table(df, OUT / 'unstandardized_coefficients.csv')


if __name__ == '__main__':
    main()
