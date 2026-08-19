import pandas as pd

# FILTERING : Keeping the rows that match a condition .

df = pd.read_csv("Data.csv")

tall = df[df["Height"] >= 2]
fat = df[df["Weight"] < 2]
legendary = df[df["Legendary"] == True]
water = df[(df["Type1"] == "Water") | (df["Type2"] == "Water")]

ff = df[(df["Type1"] == "Fire") & (df["Type2"] == "Flying")]


print(ff)