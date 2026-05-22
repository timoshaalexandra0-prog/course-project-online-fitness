import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'barriers'

DIET_RU = {
    "Schedule issues (diet)": "Проблемы<br>с расписанием",
    "Junk food temptation (diet)": "Тяга к<br>вредной пище",
    "Too difficult (diet)": "Сложно<br>соблюдать режим",
    "Don't know what/how much to eat (diet)": "Недостаток<br>знаний",
    "Can't cook at home (diet)": "Нет возможности<br>готовить",
}


def main():
    df = load_clean()
    cols = [c for c in df.columns
            if '(diet)' in c
            and c not in ('Barriers_diet', 'Other (diet)', 'No barriers (diet)')]
    data = df[cols].sum().sort_values(ascending=False)
    percentages = (data / len(df) * 100).round(1).values
    labels = [DIET_RU.get(x, x) for x in data.index]
    save_fig(vbar_with_counts(labels, data.values, percentages=percentages),
             OUT / 'diet.png')


if __name__ == '__main__':
    main()
