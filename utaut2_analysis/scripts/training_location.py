import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.utaut2 import load_raw

OUT = ROOT / 'utaut2_analysis' / 'visualizations'

PLACE_ORDER = [
    'At a gym / fitness studio',
    'At home',
    'Outdoors (park, embankment, etc.)',
    'I combine different locations',
]
PLACE_RU = {
    'At a gym / fitness studio': 'В фитнес-зале /<br>студии',
    'At home': 'Дома',
    'Outdoors (park, embankment, etc.)': 'На улице',
    'I combine different locations': 'Сочетаю разные<br>локации',
}


def main():
    df = load_raw()
    col = 'Where do you usually train?'
    counts = df[col].dropna().value_counts().reindex(PLACE_ORDER).fillna(0).astype(int)
    labels = [PLACE_RU[x] for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'training_location.png')


if __name__ == '__main__':
    main()
