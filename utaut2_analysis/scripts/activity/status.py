import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.utaut2 import load_raw

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'activity'

ACT_RU = {
    'Yes, regularly (3 or more times per week)': 'Да, регулярно<br>(3+ раз/нед.)',
    'Yes, but irregularly (less than 3 times per week)': 'Да, нерегулярно<br>(< 3 раз/нед.)',
    'No, but I plan to start': 'Нет, но<br>планирую',
    'No, and I have no plans to': 'Нет и<br>не планирую',
}
ACT_ORDER = list(ACT_RU.keys())


def main():
    df = load_raw()
    col = 'Do you currently follow any regular physical activity or wellness practice?'
    counts = df[col].value_counts().reindex(ACT_ORDER)
    labels = [ACT_RU[x] for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'status.png')


if __name__ == '__main__':
    main()
