# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('../Train_knight.csv')
data["knight"] = data["knight"].map({"Jedi": 0, "Sith": 1})

data = data.corr()

plt.figure(figsize = (15,10))
sns.heatmap(data, cmap="rocket", center=0)
plt.show()
