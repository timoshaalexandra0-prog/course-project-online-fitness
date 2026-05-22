import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'activity'

FREQ_ORDER = [
    "Occasionally / Rarely",
    "Once/twice a week (e.g. weekends)",
    "2 to 3 days a week",
    "4 to 5 days a week",
    "Daily",
]
FREQ_RU = {
    "Daily": "Ежедневно",
    "4 to 5 days a week": "4–5 дней<br>в неделю",
    "2 to 3 days a week": "2–3 дня<br>в неделю",
    "Once/twice a week (e.g. weekends)": "1–2 раза<br>в неделю",
    "Occasionally / Rarely": "Редко /<br>эпизодически",
}


def main():
    df = load_clean()
    col = "How often do you follow a wellness/fitness routine?"
    counts = df[col].dropna().value_counts()
    counts = counts.reindex([f for f in FREQ_ORDER if f in counts.index])
    labels = [FREQ_RU[x] for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'frequency.png')


if __name__ == '__main__':
    main()
