import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.utaut2 import load_raw

OUT = ROOT / 'utaut2_analysis' / 'visualizations'

GOAL_ORDER = [
    'Improving overall fitness (strength, endurance, flexibility)',
    'Losing or gaining weight',
    'Aesthetic goals (appearance)',
    'Reducing stress / improving emotional well-being',
    'Disease prevention or management',
]
GOAL_RU = {
    'Improving overall fitness (strength, endurance, flexibility)': 'Общая физическая<br>форма',
    'Losing or gaining weight': 'Снижение или<br>набор веса',
    'Aesthetic goals (appearance)': 'Эстетические<br>цели',
    'Reducing stress / improving emotional well-being': 'Снижение стресса /<br>эмоциональное<br>благополучие',
    'Disease prevention or management': 'Профилактика<br>или контроль<br>заболеваний',
}


def main():
    df = load_raw()
    col = 'What is your main goal for engaging in physical activity?'
    counts = df[col].dropna().value_counts().reindex(GOAL_ORDER).fillna(0).astype(int)
    labels = [GOAL_RU[x] for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'fitness_goal.png')


if __name__ == '__main__':
    main()
