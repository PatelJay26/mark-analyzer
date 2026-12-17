import pandas as pd

df = pd.read_csv("marks.csv")

print(df)
print("Shape:-",df.shape)
print("columns:-", df.columns.tolist())