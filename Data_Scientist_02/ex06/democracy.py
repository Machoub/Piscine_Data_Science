import sys
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, classification_report


def democracy(data, data_test, target):
    # Same split as ex04 and ex05: 80 % to learn, 20 % to grade
    Training, validation = train_test_split(data, test_size=0.2, random_state=42, stratify=data[target])
    X_train = Training.drop(columns=[target])
    y_train = Training[target]
    X_val = validation.drop(columns=[target])
    y_val = validation[target]

    forest = RandomForestClassifier(n_estimators=100, random_state=42)
    knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5))
    logistic = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))

    voting = VotingClassifier(
        estimators=[("forest", forest), ("knn", knn), ("logistic", logistic)],
        voting="hard",  # each model gives one vote, the majority wins
    )
    voting.fit(X_train, y_train)

    print("f1-score on validation (Jedi / Sith):")
    for name, model in voting.named_estimators_.items():
        pred = voting.classes_[model.predict(X_val)]
        jedi = f1_score(y_val, pred, pos_label="Jedi")
        sith = f1_score(y_val, pred, pos_label="Sith")
        print(f"  {name:<10} {jedi:.3f} / {sith:.3f}")

    pred_val = voting.predict(X_val)
    print("\nVoting Classifier Classification Report:")
    print(classification_report(y_val, pred_val))

    # Final prediction on the test set
    pred_test = voting.predict(data_test)
    with open("Voting.txt", "w") as f:
        for label in pred_test:
            f.write(f"{label}\n")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python democracy.py <Train_knight.csv> <Test_knight.csv>")
        sys.exit(1)
    data_train = pd.read_csv(sys.argv[1])
    data_test = pd.read_csv(sys.argv[2])
    democracy(data_train, data_test, "knight")
