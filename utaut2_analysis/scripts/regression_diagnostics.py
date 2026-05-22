import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
from scipy import stats
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from common_scripts.utils import (
    save_fig, save_table, PRIMARY, ACCENT, AXIS_COLOR, GRID_COLOR,
    FONT_FAMILY, FONT_SIZE,
)
from common_scripts.utaut2 import load_clean, fit_ols

OUT = ROOT / 'utaut2_analysis' / 'visualizations'


def main():
    da = load_clean()
    model = fit_ols(da)
    residuals = model.resid
    fitted = model.fittedvalues

    fig = make_subplots(rows=1, cols=2,
                        subplot_titles=('Остатки и предсказанные значения',
                                        'Q-Q plot остатков'))

    fig.add_trace(go.Scatter(x=fitted, y=residuals, mode='markers',
                             marker=dict(color=PRIMARY, size=9, opacity=0.7),
                             showlegend=False),
                  row=1, col=1)
    fig.add_hline(y=0, line_dash='dash', line_color=ACCENT, row=1, col=1)

    sorted_res = np.sort(residuals)
    theoretical = stats.norm.ppf(np.linspace(0.01, 0.99, len(sorted_res)))
    fig.add_trace(go.Scatter(x=theoretical, y=sorted_res, mode='markers',
                             marker=dict(color=PRIMARY, size=9, opacity=0.7),
                             showlegend=False),
                  row=1, col=2)
    fig.add_trace(go.Scatter(
        x=[theoretical.min(), theoretical.max()],
        y=[theoretical.min() * residuals.std(), theoretical.max() * residuals.std()],
        mode='lines', line=dict(color=ACCENT, dash='dash'), showlegend=False,
    ), row=1, col=2)

    fig.update_layout(
        paper_bgcolor='white', plot_bgcolor='white',
        font=dict(family=FONT_FAMILY, size=FONT_SIZE, color='#000000'),
        height=720, width=1300,
        margin=dict(l=70, r=60, t=80, b=70),
    )
    for ann in fig['layout']['annotations']:
        ann['font'] = dict(size=FONT_SIZE, family=FONT_FAMILY, color='#000000')
    fig.update_xaxes(showgrid=False, linecolor=AXIS_COLOR, linewidth=1,
                     tickfont=dict(size=FONT_SIZE))
    fig.update_yaxes(showgrid=True, gridcolor=GRID_COLOR,
                     linecolor=AXIS_COLOR, linewidth=1,
                     tickfont=dict(size=FONT_SIZE))

    save_fig(fig, OUT / 'regression_diagnostics.png')

    w, p = stats.shapiro(residuals)
    save_table(
        pd.DataFrame([{'Тест': 'Shapiro-Wilk (остатки)',
                       'W': round(w, 4),
                       'p-value': f'{p:.4f}'}]),
        OUT / 'regression_diagnostics.csv'
    )


if __name__ == '__main__':
    main()
