import pandas as pd

df = pd.read_csv("Data.csv")
print(df.to_string())

# df = pd.read_json("Data.json")
# print(df.to_string())