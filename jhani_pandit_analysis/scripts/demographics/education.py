import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.jhani_pandit import load_clean

OUT = ROOT / 'jhani_pandit_analysis' / 'visualizations' / 'demographics'

EDU_RU = {
    'High school': 'Среднее<br>образование',
    'Trade school': 'Профессиональное<br>училище',
    'College diploma / Certificate': 'Диплом<br>колледжа',
    'Undergraduate degree': 'Бакалавриат',
    'Masters / Post-Graduate degree': 'Магистратура<br>/ Аспирантура',
    'Postgraduate degree': 'Магистратура<br>/ Аспирантура',
    'Other': 'Другое',
}


def main():
    df = load_clean()
    col = "What is the highest level of education you have completed?"
    counts = df[col].value_counts()
    labels = [EDU_RU.get(x, x) for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'education.png')


if __name__ == '__main__':
    main()
