import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'activity'

PLACE_RU = {
    "Home - without equipment": "Дома без<br>оборудования",
    "Gym": "Спортивный<br>зал",
    "Home - with equipment": "Дома с<br>оборудованием",
    "Hybrid - gym and at home": "Комбинированно:<br>зал и дом",
    "Outdoor": "На улице<br>(парк, сад)",
}


def main():
    df = load_clean()
    counts = df["Place of wellness/fitness routine"].value_counts().sort_values(ascending=False)
    labels = [PLACE_RU.get(x, x) for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'place.png')


if __name__ == '__main__':
    main()
