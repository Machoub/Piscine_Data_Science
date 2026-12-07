# Import libraries
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

data = pd.read_csv('../Train_knight.csv')
data["knight"] = data["knight"].map({"Jedi": 1, "Sith": 0})

standardized_dataTrain = StandardScaler().fit_transform(data)

pca = PCA(n_components=31)
pca.fit_transform(standardized_dataTrain)
print("Variances (Percentage):")
print(pca.explained_variance_ratio_ * 100)
cumulative_variance_ratio = np.cumsum(pca.explained_variance_ratio_)
print("Cumulative Variances (Percentage):")
print(cumulative_variance_ratio * 100)

cumulative_variance_ratio = cumulative_variance_ratio * 100

plt.figure(figsize=(10, 6))
plt.plot(range(1, 32), cumulative_variance_ratio)
plt.xlabel('Number of Principal Components')
plt.ylabel('Variance Explained (%)')
plt.show()
