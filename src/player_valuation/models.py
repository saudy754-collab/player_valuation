from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor

def get_models():
    return {
        "linear": LinearRegression(),
        "random_forest": RandomForestRegressor(random_state=42, n_jobs=-1),
        "xgboost": XGBRegressor(),
    }

PARAM_SPACES = {
    "linear": {"fit_intercept": [True, False]},
    "random_forest": {
        "n_estimators": [100, 200, 300, 500],
        "max_depth": [5, 10, 15, 20, 30, 40],
        "min_samples_split": [2, 5, 10, 15],
        "min_samples_leaf": [1, 2, 4, 6],
        "max_features": ["sqrt", "log2"],
        "bootstrap": [True]
    }, 
    "xgboost": {
        "n_estimators": [100, 200, 300, 500],
        "learning_rate": [0.001, 0.01, 0.03, 0.05, 0.1, 0.2, 0.3],
        "max_depth": [3, 4, 5, 6, 7, 8, 10],
        "subsample": [0.5, 0.6, 0.7, 0.8],
        "colsample_bytree": [0.5, 0.6, 0.7, 0.8, 0.9, 1.0],
        "min_child_weight": [1, 2, 3, 5, 7],
        "gamma": [0, 0.1, 0.2, 0.3, 0.5, 1],
        "reg_alpha": [0, 0.01, 0.1, 1],
        "reg_lambda": [0.1, 1, 5, 10]
    }
}
