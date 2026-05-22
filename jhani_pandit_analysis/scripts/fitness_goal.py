import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations'

PURPOSE_RU = {
    "General fitness/strength/flexibility/stamina": "Общая<br>физ. форма",
    "Weight loss/gain": "Коррекция<br>веса",
    "Body building": "Набор<br>мышечной массы",
    "Mindfulness and well-being": "Психологическое<br>благополучие",
    "Stress/anxiety reduction and/or attain mindfulness": "Снижение<br>стресса",
}


def main():
    df = load_clean()
    col = "Which of the following would best describe your purpose to follow a wellness/fitness routine?"
    counts = df[col].dropna().value_counts().sort_values(ascending=False)
    labels = [PURPOSE_RU.get(x, x) for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'fitness_goal.png')


if __name__ == '__main__':
    main()
