import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'attitude'

PRICE_ORDER = [
    "Not more than Rs. 500",
    "Rs. 500 - 1000",
    "Rs. 1000-2500",
    "Rs. 2500-5000",
    "More than Rs. 5000",
]
PRICE_RU = {
    "Not more than Rs. 500": "≤ 500₹",
    "Rs. 500 - 1000": "500–1000₹",
    "Rs. 1000-2500": "1000–2500₹",
    "Rs. 2500-5000": "2500–5000₹",
    "More than Rs. 5000": "> 5000₹",
}


def main():
    df = load_clean()
    col = "How much would you be willing to pay for such an online wellness/fitness training service (INR/month)?"
    counts = df[col].dropna().value_counts()
    counts = counts.reindex([p for p in PRICE_ORDER if p in counts.index], fill_value=0)
    labels = [PRICE_RU[x] for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'price.png')


if __name__ == '__main__':
    main()
