import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'attitude'

SUBS_RU = {
    "Annual subscription": "Годовая<br>(со скидкой)",
    "Monthly subscription": "Месячная",
    "Weekly subscription": "Недельная",
    "Session-based subscription": "Сессионная<br>(пакет)",
    "Other": "Другое",
}


def main():
    df = load_clean()
    counts = df['Subscription_cycle'].dropna().value_counts()
    labels = [SUBS_RU.get(x, x) for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'subscription.png')


if __name__ == '__main__':
    main()
