import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from common_scripts.utils import vbar_with_counts, save_fig
from common_scripts.utaut2 import load_raw

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'demographics'

EDU_RU = {
    "Bachelor's degree": "Бакалавриат",
    "Incomplete higher education (Bachelor's)": "Незаконченное<br>высшее",
    "College diploma / Certificate": "Диплом<br>колледжа",
    "Master's degree / Postgraduate": "Магистратура<br>/ Аспирантура",
    "Secondary / High school": "Среднее<br>образование",
    "Other": "Другое",
}


def main():
    df = load_raw()
    col = 'What is the highest level of education you have completed?'
    counts = df[col].value_counts()
    labels = [EDU_RU.get(x, x) for x in counts.index]
    save_fig(vbar_with_counts(labels, counts.values), OUT / 'education.png')


if __name__ == '__main__':
    main()
