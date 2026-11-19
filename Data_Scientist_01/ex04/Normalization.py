import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler

data_train = pd.read_csv("../Train_knight.csv")
data_test = pd.read_csv("../Test_knight.csv")

data_train_without_knight = data_train.drop(columns=["knight"])
print(data_train_without_knight)

normalizer = MinMaxScaler()
normalizer.fit(data_train_without_knight)
data_train_normalized = normalizer.transform(data_train_without_knight)

data_train_normalized = pd.DataFrame(data_train_normalized, columns=data_train_without_knight.columns)
print(data_train_normalized)
data_train_normalized = pd.concat([data_train_normalized, data_train["knight"]], axis=1)

print(data_test)
data_test_normalized = normalizer.transform(data_test)
data_test_normalized = pd.DataFrame(data_test_normalized, columns=data_test.columns)
print(data_test_normalized)

plt.figure(figsize=(10, 6))
plt.scatter(data_train_normalized[data_train_normalized["knight"] == "Sith"]["Push"], data_train_normalized[data_train_normalized["knight"] == "Sith"]["Deflection"], color='red', alpha=0.4)
plt.scatter(data_train_normalized[data_train_normalized["knight"] == "Jedi"]["Push"], data_train_normalized[data_train_normalized["knight"] == "Jedi"]["Deflection"], color='blue', alpha=0.4)
plt.legend(["Sith", "Jedi"])

plt.figure(figsize=(10, 6))
plt.scatter(data_test_normalized["Push"], data_test_normalized["Deflection"], color='green', alpha=0.4)
plt.legend(["Knight"])
plt.show()