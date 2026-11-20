# Import libraries
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report
import matplotlib.pyplot as plt
import sys

def display_graph(accuracy_list, k_values):
    plt.plot(k_values, accuracy_list)
    plt.xlabel("k values")
    plt.ylabel("accuracy")
    plt.xticks(range(0, 31, 5))
    plt.xlim(-1, 30.5)
    plt.show()

def KNN(data, data_test, target):

    Training, validation = train_test_split(data, test_size=0.2, random_state=42, stratify=data[target])
    X_train = Training.drop(columns=[target])
    y_train = Training[target]
    X_val = validation.drop(columns=[target])
    y_val = validation[target]


    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_val = scaler.transform(X_val)

    accuracy_list = []
    kvalues = []
    for k in range(1, 30):
        model = KNeighborsClassifier(n_neighbors=k, metric='euclidean')
        model.fit(X_train, y_train)
        accuracy = model.score(X_val, y_val)
        accuracy_list.append(accuracy)
        kvalues.append(k)

    display_graph(accuracy_list, kvalues)

    k = 5
    knn = KNeighborsClassifier(n_neighbors=k, metric='euclidean')
    knn.fit(X_train, y_train)
    pred = knn.predict(X_val)
    report = classification_report(y_val, pred)
    print("KNN Classifier Classification Report:")
    print(report)

    X_test = scaler.transform(data_test)
    pred_test = knn.predict(X_test)

    with open('KNN.txt', 'w') as f:
        for p in pred_test:
            f.write(f"{p}\n")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python KNN.py <train_csv> <test_csv>")
        sys.exit(1)
    data_train = pd.read_csv(sys.argv[1])
    data_test = pd.read_csv(sys.argv[2])
    KNN(data_train, data_test, 'knight')