import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from models import get_models, PARAM_SPACES

from data import load_data, prepare_data, split_xy
from preprocessing import fit, transform

import joblib
from pathlib import Path

def main():
    x, y = split_xy(prepare_data(load_data("data/data.csv")))
    x_train, x_test, y_train, y_test = train_test_split(x, y,test_size=0.2, random_state=42)

    values = fit(x_train)
    train_ready = transform(x_train, values)
    test_ready = transform(x_test, values)

    best_score = float("inf")
    best_model = None

    for name, model in get_models().items():
        search = RandomizedSearchCV(
            model,
            PARAM_SPACES[name],
            n_iter=2 if name == "linear" else 15,
            cv=5,
            scoring="neg_root_mean_squared_error",
            random_state=42,
        )
        search.fit(train_ready, y_train)
        pred = search.best_estimator_.predict(test_ready)
        mae = mean_absolute_error(y_test, pred)
        rmse = np.sqrt(mean_squared_error(y_test, pred))
        r2 = r2_score(y_test, pred)
        print(f"{name}: CV RMSE={-search.best_score_:,.0f}  "
            f"MAE={mae:,.0f}  RMSE={rmse:,.0f}  R2={r2:.3f}")
        cv_rmse = -search.best_score_
        if cv_rmse < best_score:
            best_score = cv_rmse
            best_model = search.best_estimator_

    Path("models").mkdir(exist_ok=True)
    joblib.dump({"model": best_model, "values": values}, "models/model.joblib")
    print("Saved:", type(best_model).__name__)

if __name__ == "__main__":
    main()
