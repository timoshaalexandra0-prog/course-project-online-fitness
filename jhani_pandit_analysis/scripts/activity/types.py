import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'activity'

ACTIVITY_RU = {
    "Light physical activity": "Лёгкая<br>физическая<br>активность",
    "Rigorous physical exercise with equipments": "Силовые<br>тренировки",
    "Yoga": "Йога",
    "Meditation/mindfulness practice": "Медитация",
    "I don't follow any wellness/fitness routine": "Отсутствие<br>активности",
}


def main():
    df = load_clean()
    counts = df["Wellness/fitness_routine"].value_counts().sort_values(ascending=False)
    labels = [ACTIVITY_RU.get(x, x) for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'types.png')


if __name__ == '__main__':
    main()
