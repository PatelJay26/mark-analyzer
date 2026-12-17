import pandas as pd

df = pd.read_csv("marks.csv")

subjects= ["maths", "physics","python"]
df["average"]=df[subjects].mean(axis=1).round(2)

print(df)