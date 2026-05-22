import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'barriers'

BARRIERS_RU = {
    "Lack of motivation / time (routine)": "Нехватка<br>времени/<br>мотивации",
    "Don't know how to start (routine)": "Не знаю,<br>с чего<br>начать",
    "Can't find trainer/expert (routine)": "Нет<br>подходящего<br>тренера",
    "Can't afford personal trainer (routine)": "Не могу<br>оплатить<br>тренера",
    "Can't afford gym/classes (routine)": "Не могу<br>оплатить<br>зал",
    "No gym/classes nearby (routine)": "Нет зала<br>поблизости",
}


def main():
    df = load_clean()
    cols = [c for c in df.columns
            if '(routine)' in c
            and c not in ('Barriers_routine', 'Other (routine)', 'No barriers (routine)')]
    data = df[cols].sum().sort_values(ascending=False)
    percentages = (data / len(df) * 100).round(1).values
    labels = [BARRIERS_RU.get(x, x) for x in data.index]
    save_fig(vbar_with_counts(labels, data.values, percentages=percentages),
             OUT / 'routine.png')


if __name__ == '__main__':
    main()
