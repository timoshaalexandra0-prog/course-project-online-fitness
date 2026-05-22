import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'activity'

TIME_ORDER = ["Less than 15", "15-30", "31-45", "46-60", "More than 60"]
TIME_RU = {
    "Less than 15": "< 15",
    "15-30": "15–30",
    "31-45": "31–45",
    "46-60": "46–60",
    "More than 60": "> 60",
}


def main():
    df = load_clean()
    col = "Whenever you practice your wellness/fitness routine, how much time on average do you spend (in minutes)?"
    counts = df[col].dropna().value_counts().reindex(TIME_ORDER, fill_value=0)
    labels = [TIME_RU[x] for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'duration.png')


if __name__ == '__main__':
    main()
