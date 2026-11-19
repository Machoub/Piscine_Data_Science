import pandas as pd
import matplotlib.pyplot as plt

data_train = pd.read_csv("../Train_knight.csv")
data_test = pd.read_csv("../Test_knight.csv")

data_Sith = data_train[data_train["knight"] == "Sith"]
data_Jedi = data_train[data_train["knight"] == "Jedi"]

fig, axs = plt.subplots(2, 2, figsize=(16, 10))
axs[0, 0].scatter(data_Sith["Empowered"], data_Sith["Stims"], color='blue', alpha=0.4)
axs[0, 0].scatter(data_Jedi["Empowered"], data_Jedi["Stims"], color='red', alpha=0.4)
axs[0, 0].legend(["Sith", "Jedi"])
axs[0, 1].scatter(data_Sith["Push"], data_Sith["Deflection"], color='blue', alpha=0.4)
axs[0, 1].scatter(data_Jedi["Push"], data_Jedi["Deflection"], color='red', alpha=0.4)
axs[0, 1].legend(["Sith", "Jedi"])
axs[1, 0].scatter(data_test["Empowered"], data_test["Stims"], color='green', alpha=0.4)
axs[1, 0].legend(["Knight"])
axs[1, 1].scatter(data_test["Push"], data_test["Deflection"], color='green', alpha=0.4)
axs[1, 1].legend(["Knight"])

axs[0,0].set_xlabel("Empowered")
axs[0,0].set_ylabel("Stims")
axs[0,1].set_xlabel("Push")
axs[0,1].set_ylabel("Deflection")
axs[1,0].set_xlabel("Empowered")
axs[1,0].set_ylabel("Stims")
axs[1,1].set_xlabel("Push")
axs[1,1].set_ylabel("Deflection")

plt.tight_layout()
plt.show()