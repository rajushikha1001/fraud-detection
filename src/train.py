import joblib
from sklearn.ensemble import RandomForestClassifier
from data_preprocess import load_data


def train():
    X_train, X_test, y_train, y_test = load_data()
    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)
    joblib.dump(model, "models/fraud_model.pkl")


if __name__ == "__main__":
    train()
