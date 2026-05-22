import pandas as pd
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / 'jhani_pandit' / 'raw.xlsx'
CLEAN_PATH = ROOT / 'jhani_pandit' / 'clean.csv'

LOCATION_COL = "Location (city name or district name)"
PLACE_COL = "Your general place of wellness/fitness routine is"
ROUTINE_COL = "What would best describe a wellness/fitness routine you follow or are likely to follow?"
SUBSCRIPTION_COL = "If you were to subscribe such an online  wellness/fitness training service, what would describe the ideal subscription cycle for you?"
BARRIERS_COL = "Which of the followings would best describe the main challenge you face that restricts you from following a regular wellness/fitness routine? (you can choose more than one option)"
DIET_BARRIERS_COL = "Which of the followings would best describe the main challenge(s) you face that restrict you from following a well-balanced nutrition diet routine? (you can choose more than one option)"
ONLINE_BARRIERS_COL = "What would best describe the challenge(s) to use an online wellness/fitness service as a mainstream method to achieve your wellness/fitness goals? (you can choose more than one option)"

INDIA_LOCATIONS = {
    "Mumbai", "Palghar", "Navi mumbai", "Indore", "Vasai", "Bangalore",
    "Kolkata", "Vasai, palghar", "Calicut", "Thane", "Mumbai suburban",
    "Kolhapur", "Mumbay", "Pune", "Nanded", "Kalyan", "Bhopal",
    "Kandivali east, mumbai", "Nashik", "Bombay", "Bhandup",
    "Nagala park", "New delhi", "Kolhapye", "Kop", "Kohlapur",
    "Kohlapu", "Ahmedabad", "Jamnagar, gujarat", "Gujarat",
    "Bengaluru", "Virar", "Ichalkaranji", "Vasgade", "Bom",
    "Viman nagar", "Poona", "Vapi", "Gurugram", "Delhi",
    "Hyderabad", "Jalandhar", "Chennai", "Nellore",
}

NOT_INDIA = {
    "Nigeria, yaba,lagos.", "London", "Bucharest",
    "Singapore", "San francisco",
}

ERROR_VALUES = {"K", "M", "Ketan mehta"}

CITY_MAPPING = {
    'mumbai': 'Mumbai', 'mumbay': 'Mumbai', 'bombay': 'Mumbai', 'bom': 'Mumbai',
    'mumbai suburban': 'Mumbai', 'kandivali east, mumbai': 'Mumbai', 'bhandup': 'Mumbai',
    'kolhapur': 'Kolhapur', 'kohlapur': 'Kolhapur', 'kohlapu': 'Kolhapur',
    'kolhapye': 'Kolhapur', 'kop': 'Kolhapur', 'nagala park': 'Kolhapur',
    'pune': 'Pune', 'poona': 'Pune', 'viman nagar': 'Pune',
    'vasai': 'Vasai', 'vasai, palghar': 'Vasai',
    'bangalore': 'Bengaluru', 'bengaluru': 'Bengaluru',
    'new delhi': 'Delhi',
}

PLACE_MAPPING = {
    "home - without equipment": "Home - without equipment",
    "home - with equipment": "Home - with equipment",
    "gym / studio": "Gym",
    "sports club": "Gym",
    "sports": "Gym",
    "park": "Outdoor",
    "parks": "Outdoor",
    "garden": "Outdoor",
    "outdoor": "Outdoor",
    "outdoors": "Outdoor",
    "walking outdoor": "Outdoor",
    "walk swimming": "Outdoor",
    "hybrid - gym and at home": "Hybrid - gym and at home",
}

ROUTINE_MAPPING = {
    "Light physical activity (running, push-ups, sit-ups etc.)": "Light physical activity",
    "Swimming & cycling": "Light physical activity",
    "Badminton": "Light physical activity",
    "Walking & Stretching excercise": "Light physical activity",
    "Walking for an hour": "Light physical activity",
    "Rigorous physical exercise with equipments (e.g. weight training, cross-fit etc.)": "Rigorous physical exercise with equipments",
    "HIIT exercises from YouTube daily": "Rigorous physical exercise with equipments",
    "Yoga & breathing exercises": "Yoga",
    "Physical Exercise + Yoga": "Yoga",
    "Meditation/Mindfulness practice": "Meditation/mindfulness practice",
    "I don't follow any wellness/fitness routine": "I don't follow any wellness/fitness routine",
}

SUBSCRIPTION_MAPPING = {
    "Annual subscription with price discount benefits": "Annual subscription",
    "Monthly subscription at a price slightly higher than annual subscription": "Monthly subscription",
    "Weekly subscription at a price slightly higher than monthly subscription": "Weekly subscription",
    "Session based subscription - i.e. top up with a number of sessions with flexibility to use those over a period of time at a higher price": "Session-based subscription",
    "Without clear advantage, don't see a point in paying.": "Other",
    "Not interested - so far outdoor is working fine": "Other",
    "No": "Other",
    "Half yearly": "Other",
}

BARRIER_MAPPING = {
    "Lack of motivation / time": "Lack of motivation / time (routine)",
    "Want a personal trainer but can't afford": "Can't afford personal trainer (routine)",
    "Can't afford to spend on gym/classes subscription": "Can't afford gym/classes (routine)",
    "Can't find a good trainer/expert practitioner": "Can't find trainer/expert (routine)",
    "Unavailability of a good gym/classes nearby": "No gym/classes nearby (routine)",
    "Don't know where and how to start": "Don't know how to start (routine)",
    "I follow a regular wellness/fitness routine": "No barriers (routine)",
    "Maintaining a proper diet": "Other (routine)",
    "Diet": "Other (routine)",
    "Lack of time is all": "Other (routine)",
    "Walking an hour": "Other (routine)",
    "Lack of yoga center...so prefer walking atleast 10000 steps .": "Other (routine)",
}

DIET_BARRIER_MAPPING = {
    "Find it too difficult to follow a routine": "Too difficult (diet)",
    "Temptation for junk food": "Junk food temptation (diet)",
    "My schedule doesn't permit regularity in my eating habits": "Schedule issues (diet)",
    "Lack of understanding what to eat when and in what proportion": "Don't know what/how much to eat (diet)",
    "Can't cook at home": "Can't cook at home (diet)",
    "I follow a balanced diet routine": "No barriers (diet)",
    "I don't care enough": "Other (diet)",
}

ONLINE_BARRIER_MAPPING = {
    "Absence of ambience of a gym/studio and fellow members in online mode": "No ambience (online)",
    "I don’t think online training is effective": "Not effective (online)",
    "I don't want to invest in buying any accessories at home": "No accessories (online)",
    "Instant feedback is very important to me which I think online delivery wellness/fitness services lack": "Need feedback (online)",
    "I don't have access to right kind of space to practice regularly": "No space (online)",
}


def norm_loc(x):
    if pd.isna(x):
        return ""
    return " ".join(str(x).strip().split()).casefold()


def map_country(location, india_set, not_india_set, error_set):
    loc = norm_loc(location)
    if loc in error_set or loc == "":
        return "error"
    if loc in india_set:
        return "India"
    if loc in not_india_set:
        return "Not India"
    return "unknown"


def encode_multiselect(series, mapping, fallback_label):
    return (
        series.fillna("")
        .astype("string")
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
        .str.split(",")
        .apply(lambda xs: ", ".join(sorted({
            mapping.get(x.strip(), fallback_label)
            for x in xs if x.strip()
        })))
    )


def zero_out_no_barriers(dummies, no_barriers_col):
    if no_barriers_col in dummies.columns:
        other_cols = dummies.columns.drop(no_barriers_col)
        has_other = dummies[other_cols].sum(axis=1) > 0
        dummies.loc[has_other, no_barriers_col] = 0
    return dummies


def main():
    df = pd.read_excel(RAW_PATH)
    india_norm = {norm_loc(x) for x in INDIA_LOCATIONS}
    not_india_norm = {norm_loc(x) for x in NOT_INDIA}
    error_norm = {norm_loc(x) for x in ERROR_VALUES}

    df["Country"] = df[LOCATION_COL].apply(
        lambda loc: map_country(loc, india_norm, not_india_norm, error_norm)
    )
    df = df[df["Country"] == "India"].copy()

    df["Location_norm"] = (
        df[LOCATION_COL]
        .apply(norm_loc)
        .replace("", np.nan)
        .map(lambda x: CITY_MAPPING.get(x, x.title()) if pd.notna(x) else x)
    )

    place_key = (
        df[PLACE_COL]
        .astype("string")
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
        .str.casefold()
    )
    df["Place of wellness/fitness routine"] = place_key.map(PLACE_MAPPING)

    routine_clean = (
        df[ROUTINE_COL]
        .astype("string")
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )
    df["Wellness/fitness_routine"] = routine_clean.map(ROUTINE_MAPPING)

    sub_clean = (
        df[SUBSCRIPTION_COL]
        .astype("string")
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )
    df["Subscription_cycle"] = sub_clean.map(SUBSCRIPTION_MAPPING)

    df["Barriers_routine"] = encode_multiselect(df[BARRIERS_COL], BARRIER_MAPPING, "Other (routine)")
    routine_dummies = zero_out_no_barriers(
        df["Barriers_routine"].str.get_dummies(sep=", ").astype(int),
        "No barriers (routine)",
    )
    df = pd.concat([df, routine_dummies], axis=1)

    df["Barriers_diet"] = encode_multiselect(df[DIET_BARRIERS_COL], DIET_BARRIER_MAPPING, "Other (diet)")
    diet_dummies = zero_out_no_barriers(
        df["Barriers_diet"].str.get_dummies(sep=", ").astype(int),
        "No barriers (diet)",
    )
    df = pd.concat([df, diet_dummies], axis=1)

    df["Barriers_online"] = (
        df[ONLINE_BARRIERS_COL]
        .astype("string")
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
        .apply(lambda t: (
            ", ".join(sorted({
                ONLINE_BARRIER_MAPPING[k]
                for k in ONLINE_BARRIER_MAPPING
                if (not pd.isna(t)) and (k in t)
            })) or ("Other (online)" if (not pd.isna(t)) and t else "")
        ))
        .replace({"": np.nan})
    )
    online_dummies = (
        df["Barriers_online"]
        .fillna("")
        .str.get_dummies(sep=", ")
        .astype(int)
    )
    df = pd.concat([df, online_dummies], axis=1)

    df.to_csv(CLEAN_PATH, index=False, encoding='utf-8')


if __name__ == '__main__':
    main()
