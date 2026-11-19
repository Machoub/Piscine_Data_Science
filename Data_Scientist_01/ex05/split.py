import pandas as pd
import sys
from sklearn.model_selection import train_test_split

def split(data_train):
    df = pd.read_csv(data_train)

    Training, Validation = train_test_split(df, test_size=0.2, random_state=42, stratify=df["knight"])
    Training.to_csv("Training_knight.csv", index=False)
    Validation.to_csv("Validation_knight.csv", index=False)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python split.py Train_knight.csv")
        sys.exit(1)
    split(sys.argv[1])