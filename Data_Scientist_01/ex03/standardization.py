import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

data_train = pd.read_csv("../Train_knight.csv")
data_test = pd.read_csv("../Test_knight.csv")
data_train_without_knight = data_train.drop(columns=["knight"])
print(data_train_without_knight)

scaler = StandardScaler()
scaler.fit(data_train_without_knight)
data_train_scaled = scaler.transform(data_train_without_knight)

data_train_scaled = pd.DataFrame(data_train_scaled, columns=data_train_without_knight.columns)
print(data_train_scaled)
data_train_scaled = pd.concat([data_train_scaled, data_train["knight"]], axis=1)

print(data_test)
data_test_scaled = scaler.transform(data_test)
data_test_scaled = pd.DataFrame(data_test_scaled, columns=data_test.columns)
print(data_test_scaled)

plt.figure(figsize=(10, 6))
plt.scatter(data_train_scaled[data_train_scaled["knight"] == "Sith"]["Empowered"], data_train_scaled[data_train_scaled["knight"] == "Sith"]["Stims"], color='blue', alpha=0.4)
plt.scatter(data_train_scaled[data_train_scaled["knight"] == "Jedi"]["Empowered"], data_train_scaled[data_train_scaled["knight"] == "Jedi"]["Stims"], color='red', alpha=0.4)
plt.legend(["Sith", "Jedi"])

plt.figure(figsize=(10, 6))
plt.scatter(data_test_scaled["Empowered"], data_test_scaled["Stims"], color='green', alpha=0.4)
plt.legend(["Knight"])
plt.show()