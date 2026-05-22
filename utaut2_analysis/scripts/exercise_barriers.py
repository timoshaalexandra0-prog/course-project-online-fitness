import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.utaut2 import load_raw

OUT = ROOT / 'utaut2_analysis' / 'visualizations'

BAR_ORDER = [
    'Lack of time', 'Lack of motivation',
    'Financial constraints (expensive gym, trainer)',
    'Do not know where or how to start',
    'Health issues / injuries',
    'No suitable facilities nearby', 'Other',
]
BAR_RU = {
    'Lack of time': 'Нехватка<br>времени',
    'Lack of motivation': 'Нехватка<br>мотивации',
    'Financial constraints (expensive gym, trainer)': 'Финансовые<br>ограничения',
    'Do not know where or how to start': 'Не знаю,<br>с чего начать',
    'Health issues / injuries': 'Проблемы со<br>здоровьем',
    'No suitable facilities nearby': 'Нет подходящей<br>инфраструктуры',
    'Other': 'Другое',
}


def main():
    df = load_raw()
    col = 'If you exercise less regularly than you would like, what is holding you back?\n If you are satisfied with your current frequency - skip this question.'
    sub = df[df[col].notna()].copy()
    counts = pd.Series({
        opt: sub[col].fillna('').str.contains(opt, regex=False).sum()
        for opt in BAR_ORDER
    })
    percentages = (counts / len(sub) * 100).round(1).values
    labels = [BAR_RU[x] for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values, percentages=percentages),
             OUT / 'exercise_barriers.png')


if __name__ == '__main__':
    main()
