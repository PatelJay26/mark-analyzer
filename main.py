import pandas as pd

df = pd.read_csv("marks.csv")

subjects= ["maths", "physics","python"]
df["average"]=df[subjects].mean(axis=1).round(2)

df["grade"]=pd.cut(
    df["average"],
    bins=[0,60,75,85,100],
    labels=["D","C","B","A"],
    include_lowest=True,
)
print(df)

topper = df.loc[df["average"].idxmax()]
print("Topper:",topper["name"],"-",topper["average"])

subject_avg= df[subjects].mean(axis=0).round(2)
print("\nAverage per subject")
print(subject_avg)

ranked = df.sort_values("average",ascending=False).reset_index(drop=True)
ranked["rank"]=ranked.index + 1

print("\n Ranking:")
print(ranked[["rank","name","average","grade"]])

ranked.to_csv("Results.csv",index=False)
