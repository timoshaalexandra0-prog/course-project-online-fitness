import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'barriers'

ONLINE_RU = {
    "No ambience (online)": "Отсутствие<br>атмосферы зала",
    "Not effective (online)": "Сомнения<br>в эффективности",
    "No accessories (online)": "Отсутствие<br>оборудования",
    "Need feedback (online)": "Нужна<br>обратная связь",
    "No space (online)": "Нет места<br>для занятий",
}


def main():
    df = load_clean()
    cols = [c for c in df.columns
            if '(online)' in c
            and c not in ('Barriers_online', 'Other (online)')]
    data = df[cols].sum().sort_values(ascending=False)
    percentages = (data / len(df) * 100).round(1).values
    labels = [ONLINE_RU.get(x, x) for x in data.index]
    save_fig(vbar_with_counts(labels, data.values, percentages=percentages),
             OUT / 'online.png')


if __name__ == '__main__':
    main()
