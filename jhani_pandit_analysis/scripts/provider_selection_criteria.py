import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import pandas as pd
import plotly.graph_objects as go
from common_scripts.utils import save_fig, FONT_FAMILY, FONT_SIZE, AXIS_COLOR, GRID_COLOR
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations'

CRITERIA_COLS = {
    "Please rate your preferences for each of the following criteria while choosing a wellness/fitness service provider [Price of service]": "Стоимость услуг",
    "Please rate your preferences for each of the following criteria while choosing a wellness/fitness service provider [Expertise credibility of the trainer(s)]": "Квалификация тренера",
    "Please rate your preferences for each of the following criteria while choosing a wellness/fitness service provider [Language of training/practice instructions in your regional language as compared to English?]": "Язык проведения",
    "Please rate your preferences for each of the following criteria while choosing a wellness/fitness service provider [Flexibility of choosing different time slots for training/practice on different days]": "Гибкость расписания",
    "Please rate your preferences for each of the following criteria while choosing a wellness/fitness service provider [Availability of hybrid options for training/practice (ability to choose online and offline training session as per my convenience)]": "Гибридный формат",
}

RATING_ORDER = ["Very Important", "Important", "Neutral", "Not so important", "Not important at all"]
RATING_RU = {"Very Important": "Очень важно", "Important": "Важно", "Neutral": "Нейтрально",
             "Not so important": "Не очень важно", "Not important at all": "Совсем не важно"}
COLORS = ['#4A4A4A', '#6A6A6A', '#8A8A8A', '#B5B5B5', '#DEDEDE']
TEXT_COLORS = ['white', 'white', 'black', 'black', 'black']


def main():
    df = load_clean()

    data = []
    for col_eng, col_ru in CRITERIA_COLS.items():
        counts = df[col_eng].value_counts()
        total = counts.sum()
        pcts = [counts.get(r, 0) / total * 100 for r in RATING_ORDER]
        data.append({'criterion': col_ru, 'percentages': pcts})

    fig = go.Figure()
    for i, rating in enumerate(RATING_ORDER):
        values = [item['percentages'][i] for item in data]
        labels = [item['criterion'] for item in data]
        fig.add_trace(go.Bar(
            name=RATING_RU[rating], y=labels, x=values, orientation='h',
            marker=dict(color=COLORS[i], line=dict(color='white', width=1)),
            text=[f'{v:.1f}%' for v in values],
            textposition='inside',
            textfont=dict(size=FONT_SIZE, color=TEXT_COLORS[i], family=FONT_FAMILY),
            hovertemplate='<b>%{y}</b><br>' + RATING_RU[rating] + ': %{x:.1f}%<extra></extra>',
        ))

    fig.update_layout(
        barmode="stack", showlegend=True,
        paper_bgcolor="white", plot_bgcolor="white",
        font=dict(family=FONT_FAMILY, size=FONT_SIZE, color="#000000"),
        xaxis=dict(title="Процент респондентов, %",
                   tickfont=dict(size=FONT_SIZE), showgrid=True,
                   gridcolor=GRID_COLOR, linecolor=AXIS_COLOR, linewidth=1,
                   range=[0, 100]),
        yaxis=dict(title="", tickfont=dict(size=FONT_SIZE),
                   showgrid=False, linecolor=AXIS_COLOR, linewidth=1),
        legend=dict(title="<b>Оценка важности</b>", orientation="h",
                    yanchor="bottom", y=-0.45, xanchor="center", x=0.5,
                    font=dict(size=FONT_SIZE)),
        margin=dict(l=320, r=80, t=40, b=220),
        width=1800, height=900,
    )

    save_fig(fig, OUT / 'provider_selection_criteria.png')


if __name__ == '__main__':
    main()
