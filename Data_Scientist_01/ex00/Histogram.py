import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data_test = pd.read_csv("../Test_knight.csv")
data_train = pd.read_csv("../Train_knight.csv")

data_Jedi = data_train[data_train["knight"] == "Jedi"]
data_Sith = data_train[data_train["knight"] == "Sith"]

data_Jedi = data_Jedi.drop(columns=["knight"])
data_Sith = data_Sith.drop(columns=["knight"])
col = len(data_test.columns) / 6
rows = len(data_test.columns) / col

fig, axs = plt.subplots(int(rows), int(col), figsize=(15, 15))
for i, column in enumerate(data_test.columns):
    ax = axs[i // int(col), i % int(col)]
    ax.hist(data_test[column], bins=40, color='lightgreen', alpha=0.5)
    ax.set_title(column)
    ax.legend(["Knight"])

fig, axs = plt.subplots(int(rows), int(col), figsize=(15, 15))
for i, column in enumerate(data_Jedi.columns):
    ax = axs[i // int(col), i % int(col)]
    ax.hist(data_Sith[column], bins=40, color='red', alpha=0.5)
    ax.hist(data_Jedi[column], bins=40, color='blue', alpha=0.5)

    ax.set_title(column)
    ax.legend(["Sith", "Jedi"])

plt.tight_layout()
plt.show()