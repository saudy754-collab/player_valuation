import pandas as pd

def load_data(path):
    df = pd.read_csv(path, low_memory=False)
    return df

def prepare_data(data):
    data = data.copy()
    data = data.loc[data['target_market_value_eur'] > 0]
    data['date_unix'] = pd.to_datetime(data['date_unix'], dayfirst=False)
    data['date_of_birth'] = pd.to_datetime(data['date_of_birth'], dayfirst=False)
    data['age'] = data['date_unix'].dt.year - data['date_of_birth'].dt.year
    data['val_yr'] = 2026 - data['date_unix'].dt.year
    return data

def split_xy(data):
    x=data.drop(["player_id" ,"date_of_birth", "date_of_death", "fourth_club_name", "player_name","date_of_last_contract_extension","country_of_birth","contract_expires","joined","contract_there_expires", "target_market_value_eur", "date_unix"],axis=1)
    y = data['target_market_value_eur']
    return x, y

if __name__ == "__main__":
    data = prepare_data(load_data("data/data.csv"))
    x, y = split_xy(data)
    print(x.shape, y.shape)
