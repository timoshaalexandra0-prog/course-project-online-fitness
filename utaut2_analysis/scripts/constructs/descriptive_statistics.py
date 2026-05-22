import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from common_scripts.utils import save_table
from common_scripts.utaut2 import CONSTRUCTS, CONSTRUCT_NAMES, load_clean

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'constructs'


def main():
    da = load_clean()
    desc = da[list(CONSTRUCTS)].agg(['mean', 'std', 'min', 'median', 'max']).T.round(2)
    desc.columns = ['Среднее', 'SD', 'Мин', 'Медиана', 'Макс']
    desc.insert(0, 'Конструкт', [CONSTRUCT_NAMES[c] for c in desc.index])
    desc.index.name = 'Код'
    desc = desc.reset_index()
    save_table(desc, OUT / 'descriptive_statistics.csv')


if __name__ == '__main__':
    main()
