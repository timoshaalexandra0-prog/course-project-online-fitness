import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'demographics'

AGE_ORDER = ["Less than 18", "18-24", "25-34", "35-44", "45-54", "More than 55"]
AGE_RU = {"Less than 18": "< 18", "18-24": "18–24", "25-34": "25–34",
          "35-44": "35–44", "45-54": "45–54", "More than 55": "> 55"}


def main():
    df = load_clean()
    counts = df["Age (in years)"].value_counts().reindex(AGE_ORDER)
    labels = [AGE_RU[a] for a in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'age.png')


if __name__ == '__main__':
    main()
