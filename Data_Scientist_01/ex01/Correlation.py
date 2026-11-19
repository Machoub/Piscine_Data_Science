import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data_train = pd.read_csv("../Train_knight.csv")
data_train["knight"] = data_train["knight"].map({"Jedi": 1, "Sith": 0})

# df = data_train.corr()
# print(df["knight"].sort_values(ascending=False))

data_train = data_train - data_train.mean()
cov = data_train.cov()["knight"]
X = data_train.std()
Y = data_train["knight"].std()
corr = cov / (X * Y)

print(corr.sort_values(ascending=False))
