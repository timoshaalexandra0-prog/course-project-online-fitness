import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import pandas as pd
from scipy import stats
from common_scripts.utils import save_table
from common_scripts.utaut2 import load_clean

OUT = ROOT / 'utaut2_analysis' / 'visualizations' / 'group_comparisons'


def main():
    da = load_clean()

    male = da.loc[da['What is your gender?'] == 'Male', 'BI']
    female = da.loc[da['What is your gender?'] == 'Female', 'BI']
    U, p_gender = stats.mannwhitneyu(male, female, alternative='two-sided')

    age_groups = [g.values for _, g in da.groupby('What is your age?')['BI']
                  if len(g) >= 5]
    if len(age_groups) >= 2:
        H_age, p_age = stats.kruskal(*age_groups)
    else:
        H_age, p_age = None, None

    rows = [
        {'Тест': 'Mann-Whitney (пол)',
         'Статистика': f'U = {U:.0f}',
         'p-value': f'{p_gender:.4f}',
         'Группы': f'Male n={len(male)}, M={male.mean():.2f}; Female n={len(female)}, M={female.mean():.2f}'},
    ]
    if H_age is not None:
        rows.append({
            'Тест': 'Kruskal-Wallis (возраст)',
            'Статистика': f'H = {H_age:.2f}',
            'p-value': f'{p_age:.4f}',
            'Группы': f'{len(age_groups)} групп с n ≥ 5',
        })

    save_table(pd.DataFrame(rows), OUT / 'gender_age.csv')


if __name__ == '__main__':
    main()
