# Import libraries
import pandas as pd
from statsmodels.stats.outliers_influence import variance_inflation_factor

def vif(data):
    vif_data = pd.DataFrame()
    vif_data["feature"] = data.columns
    vif_data["VIF"] = [variance_inflation_factor(data.values, i) for i in range(len(data.columns))]
    vif_data["Tolerance"] = 1 / vif_data["VIF"] 
    return vif_data.sort_values("VIF", ascending=False)

data = pd.read_csv('../Train_knight.csv')
X= data.drop(columns=["knight"])

vif_data = vif(X)
print(vif_data.sort_values("VIF", ascending=False))

while vif_data["VIF"].max() > 5:
    feature_to_drop = vif_data.sort_values("VIF", ascending=False)["feature"].iloc[0]
    X = X.drop(columns=[feature_to_drop])
    vif_data = vif(X)
print("VIF Data:\n",vif_data.sort_values("VIF", ascending=False))
