import pandas as pd
from pathlib import Path
import statsmodels.api as sm

CONSTRUCTS = ('PU', 'PEOU', 'SI', 'FC', 'HM', 'PV', 'HAB', 'BI')
PREDICTORS = ('PU', 'PEOU', 'SI', 'FC', 'HM', 'PV', 'HAB')

CONSTRUCT_NAMES = {
    'PU':   'Воспринимаемая полезность',
    'PEOU': 'Лёгкость использования',
    'SI':   'Социальное влияние',
    'FC':   'Поддерживающие условия',
    'HM':   'Гедоническая мотивация',
    'PV':   'Ценность цены',
    'HAB':  'Привычка',
    'BI':   'Поведенческое намерение',
}

CONSTRUCT_ITEMS = {
    'PU': [
        ' Using an online fitness service would help me achieve my health and fitness goals more effectively.',
        'Online training would allow me to exercise more regularly than I do now.',
        'Online fitness services provide sufficient quality to support meaningful progress.',
    ],
    'PEOU': [
        'I find it easy to use fitness apps or online training platforms.',
        'The interface of most fitness apps / online platforms is clear and user-friendly.',
        'I can easily find an online fitness service that suits my needs.',
    ],
    'SI': [
        'People who are important to me (friends, family, colleagues) would encourage me to use online fitness services.',
        'Many people in my social circle already use online formats for exercise or wellness.',
        'The growing popularity of online fitness in society motivates me to try it.',
    ],
    'FC': [
        'I have the necessary devices (smartphone, tablet, or laptop) to use online fitness services.',
        'I have enough space at home to follow online workout videos.',
        'My internet connection is reliable enough to stream online workouts without interruption.',
    ],
    'HM': [
        'I find the idea of working out through an app or online platform genuinely enjoyable.',
        'Being able to exercise whenever and wherever I choose feels motivating and appealing to me.',
        'Features like progress tracking, streaks, and achievements in fitness apps make exercising more fun.',
    ],
    'PV': [
        'Online fitness services offer better value for money than a gym membership or personal trainer.',
        'I am willing to pay for an online fitness service if it delivers real, measurable value.',
        'The pricing of online fitness services I am aware of seems reasonable for what they offer.',
    ],
    'HAB': [
        'Using digital tools or apps to support my exercise routine has become a natural part of my lifestyle.',
        'When I think about exercising, turning to an app or online resource is my first instinct.',
        'I regularly use online resources (videos, apps, platforms) as part of my fitness routine.',
    ],
    'BI': [
        'I intend to use an online fitness service within the next three months.',
        '  I plan to make online fitness a regular part of my physical activity routine in the future.',
        ' If a suitable online fitness service were available to me, I would use it.',
    ],
}

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / 'utaut2' / 'raw.xlsx'
CLEAN_PATH = ROOT / 'utaut2' / 'clean.csv'


def load_clean():
    return pd.read_csv(CLEAN_PATH)


def load_raw():
    return pd.read_excel(RAW_PATH)


def cronbach_alpha(items_df):
    items = items_df.dropna()
    k = items.shape[1]
    return (k / (k - 1)) * (1 - items.var(ddof=1).sum() / items.sum(axis=1).var(ddof=1))


def interpret_alpha(a):
    if a >= 0.9:
        return 'отличная'
    if a >= 0.8:
        return 'хорошая'
    if a >= 0.6:
        return 'приемлемая'
    return 'низкая'


def alpha_if_deleted(items_df, code, names):
    items = list(items_df.columns)
    full_alpha = cronbach_alpha(items_df)
    rows = []
    for q in items:
        reduced = [i for i in items if i != q]
        a = cronbach_alpha(items_df[reduced])
        rows.append({
            'Код': code,
            'Конструкт': names[code],
            'Удалённый пункт': q,
            'α полной шкалы': round(full_alpha, 3),
            'α без пункта': round(a, 3),
            'Δα': round(a - full_alpha, 3),
        })
    return pd.DataFrame(rows)


def fit_ols(df, *, target='BI', predictors=PREDICTORS):
    X = sm.add_constant(df[list(predictors)])
    return sm.OLS(df[target], X).fit()


def fit_ols_standardized(df, *, target='BI', predictors=PREDICTORS):
    X = (df[list(predictors)] - df[list(predictors)].mean()) / df[list(predictors)].std()
    y = (df[target] - df[target].mean()) / df[target].std()
    return sm.OLS(y, sm.add_constant(X)).fit()
