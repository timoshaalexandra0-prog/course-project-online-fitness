import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'attitude'

ORDER = ["I am not interested to try",
         "I may try only if I find something very interesting",
         "I am interested to try out",
         "I have already tried"]
LABELS_RU = {"I am not interested to try": "Не заинтересован",
             "I may try only if I find something very interesting": "Попробую, если<br>найду интересное",
             "I am interested to try out": "Заинтересован<br>попробовать",
             "I have already tried": "Уже<br>пробовал"}


def main():
    df = load_clean()
    col = "How likely would you be to try a remote/online mode of training for your wellness/fitness routine?"
    counts = df[col].dropna().value_counts()
    counts = counts.reindex([x for x in ORDER if x in counts.index])
    labels = [LABELS_RU[x] for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'interest.png')


if __name__ == '__main__':
    main()
