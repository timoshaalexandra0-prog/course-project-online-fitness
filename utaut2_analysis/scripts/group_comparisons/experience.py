import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from scipy import stats
import plotly.graph_objects as go
from common_scripts.utils import (
    save_fig, save_table, PRIMARY, PRIMARY_DARK, AXIS_COLOR, GRID_COLOR,
    FONT_FAMILY, FONT_SIZE,
)
from common_scripts.utaut2 import load_clean

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'group_comparisons'

EXP_COL = 'Have you ever used online fitness or wellness services?'
EXP_SHORT = {
    'No': 'Нет опыта',
    'Yes, tried in the past but no longer use them': 'Пробовал ранее',
    'Yes, currently use them': 'Использует сейчас',
}
ORDER = ['Нет опыта', 'Пробовал ранее', 'Использует сейчас']


def main():
    da = load_clean()
    da['exp_ru'] = da[EXP_COL].map(EXP_SHORT)

    groups = da.groupby(EXP_COL)['BI']
    H, p = stats.kruskal(*[g.values for _, g in groups])

    rows = [{'Группа': EXP_SHORT[name], 'N': len(g),
             'M': round(g.mean(), 2), 'SD': round(g.std(), 2)}
            for name, g in groups]
    rows.append({'Группа': 'Kruskal-Wallis', 'N': '', 'M': f'H = {H:.2f}',
                 'SD': f'p = {p:.4f}'})
    save_table(pd.DataFrame(rows), OUT / 'experience.csv')

    fig = go.Figure()
    for name in ORDER:
        fig.add_trace(go.Box(
            y=da.loc[da['exp_ru'] == name, 'BI'], name=name,
            marker_color=PRIMARY, line_color=PRIMARY_DARK, boxmean=True,
        ))
    fig.update_layout(
        showlegend=False, paper_bgcolor='white', plot_bgcolor='white',
        font=dict(family=FONT_FAMILY, size=FONT_SIZE, color='#000000'),
        xaxis=dict(tickfont=dict(size=FONT_SIZE),
                   linecolor=AXIS_COLOR, linewidth=1),
        yaxis=dict(title=dict(text='Значение BI', font=dict(size=FONT_SIZE + 1)),
                   tickfont=dict(size=FONT_SIZE), showgrid=True,
                   gridcolor=GRID_COLOR, zeroline=False,
                   linecolor=AXIS_COLOR, linewidth=1, range=[1, 5.1]),
        margin=dict(l=70, r=60, t=40, b=100),
        width=1100, height=720,
    )
    save_fig(fig, OUT / 'experience.png')


if __name__ == '__main__':
    main()
