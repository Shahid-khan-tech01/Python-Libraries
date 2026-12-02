import pandas as pd

# Aggregate functions : Reduces a set of values into a single summary value
#                               used to analyze the data
#                               Often used by groupby() function

df = pd.read_csv("data.csv")

#           Whole data Frame :

# print(df.mean(numeric_only= True))
# print(df.sum(numeric_only= True))
# print(df.max(numeric_only= True))
# print(df.max(numeric_only= True))
# print(df.count())

#        Single Column :

# print(df["Height"].mean())
# print(df["Height"].median())
# print(df["Height"].max())
# print(df["Height"].min())
# print(df["Height"].sum())
# print(df["Height"].count())


#    Using Gropuby() Function  :

group= df.groupby("Type1")

# print(group["Height"].mean())
# print(group["Height"].median())
# print(group["Height"].max())
# print(group["Height"].min())
# print(group["Height"].sum())
print(group["Height"].count())
