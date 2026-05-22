import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from common_scripts.utils import box_panel, save_fig
from common_scripts.utaut2 import CONSTRUCTS, load_clean

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'constructs'


def main():
    da = load_clean()
    save_fig(box_panel(da, list(CONSTRUCTS)), OUT / 'distribution.png')


if __name__ == '__main__':
    main()
