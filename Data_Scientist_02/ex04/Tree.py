import pandas as pd
import sys
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import plot_tree
from sklearn.metrics import f1_score, classification_report
import matplotlib.pyplot as plt

def display_tree(model, feature_names):
    tree = model.estimators_[0]
    plt.figure(figsize=(20, 10))
    plot_tree(tree, feature_names=feature_names, class_names=model.classes_, filled=True)
    plt.title("Decision Tree from the Random Forest")
    plt.show()

def random_forest(data, data_test, target):

    Training, validation = train_test_split(data, test_size=0.2, random_state=42, stratify=data[target])

    X_train = Training.drop(columns=[target])
    y_train = Training[target]
    X_validation = validation.drop(columns=[target])
    y_validation = validation[target]

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model_train = model.fit(X_train, y_train)
    predictions_val_y = model_train.predict(X_validation)
    print("Random Forest Classifier Accuracy:", model_train.score(X_validation, y_validation))

    f1 = f1_score(y_validation, predictions_val_y, average='binary', pos_label=model_train.classes_[1])
    print(f"Random Forest Classifier F1 Score: {f1*100:.2f}%")
    print("Random Forest Classifier Classification Report:")
    print(classification_report(y_validation, predictions_val_y))
    predictions = model_train.predict(data_test)
    with open('Tree.txt', 'w') as f:
        for pred in predictions:
            f.write(f"{pred}\n")

    display_tree(model_train, X_train.columns)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python Tree.py <train_csv> <test_csv>")
        sys.exit(1)
    data_train = pd.read_csv(sys.argv[1])
    data_test = pd.read_csv(sys.argv[2])
    random_forest(data_train, data_test, 'knight')