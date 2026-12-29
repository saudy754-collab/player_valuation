import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder
from scipy.stats import boxcox_normmax
from scipy.special import boxcox1p
from groups import COUNTRY_GROUPS, CLUB_GROUPS

CLUB_COLS = ["current_club_name", "on_loan_from_club_name",
             "second_club_name", "third_club_name"]

CAT_COLS = ["position", "main_position", "foot", "contract_option",
            "citizenship_group"] + [col + "_group" for col in CLUB_COLS]

MEDIAN_COLS = ["height", "injury_count", "days_missed", "last_transfer_fee", "age"]
ZERO_COLS = ["minutes_played","assists","goals","red_cards","yellow_cards"]
NONE_COLS = ["on_loan_from_club_name", "second_club_name",
             "third_club_name", "contract_option"]
def fit(x_train):
    x = x_train.copy()
    x["height"] = x["height"].replace(0, np.nan)
    never_moved = x["second_club_name"].isna() & x["last_transfer_fee"].isna()
    x.loc[never_moved, "last_transfer_fee"] = 0
    values = {}
    values["medians"] = x[MEDIAN_COLS].median() 
    values["foot_mode"] = x["foot"].mode()[0] 

    values["lambdas"] = {}
    filled = transform(x_train, values)
    numeric_cols = MEDIAN_COLS + ZERO_COLS

    for col in numeric_cols:
        if filled[col].skew() > 0.5:
            values["lambdas"][col] = boxcox_normmax(filled[col] + 1)

    grouped = transform(x_train, values)
    encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    encoder.fit(grouped[CAT_COLS])
    values["encoder"] = encoder

    return values

def transform(x, values):
    x = x.copy()
    x["height"] = x["height"].replace(0, np.nan)
    never_moved = x["second_club_name"].isna() & x["last_transfer_fee"].isna()
    x.loc[never_moved, "last_transfer_fee"] = 0

    x[MEDIAN_COLS] = x[MEDIAN_COLS].fillna(values["medians"])
    x[ZERO_COLS] = x[ZERO_COLS].fillna(0)
    x[NONE_COLS] = x[NONE_COLS].fillna("None")
    x["foot"] = x["foot"].fillna(values["foot_mode"])

    for col, lam in values["lambdas"].items():
        x[col] = boxcox1p(x[col], lam)

    x["citizenship_group"] = x["citizenship"].map(COUNTRY_GROUPS).fillna("Other")

    for col in CLUB_COLS:
        x[col + "_group"] = x[col].map(CLUB_GROUPS).fillna("Other")

    x = x.drop(columns=CLUB_COLS + ["citizenship"])

    if "encoder" in values:
        encoder = values["encoder"]
        encoded = pd.DataFrame(
            encoder.transform(x[CAT_COLS]),
            columns=encoder.get_feature_names_out(),
            index=x.index,
        )
        x = pd.concat([x.drop(columns=CAT_COLS), encoded], axis=1)

    return x

if __name__ == "__main__":
    from sklearn.model_selection import train_test_split
    from data import load_data, prepare_data, split_xy

    x, y = split_xy(prepare_data(load_data("data/data.csv")))
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

    values = fit(x_train)

    train_ready = transform(x_train, values)
    test_ready = transform(x_test, values)

    print(train_ready.shape)
    print(test_ready.shape)
    print(list(train_ready.columns) == list(test_ready.columns))
    print(train_ready.filter(like="current_club_name_group").sum())
    for col, cats in zip(CAT_COLS, values["encoder"].categories_):
        print(col, len(cats), list(cats[:5]))
    
