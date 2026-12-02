import pandas as pd

# Data Cleaning : The process of fixing / removing :
#                       incomplete, incorrect, or irrelevant data.
#                       ~75% of work done with pandas is data cleaning.

df = pd.read_csv("Data.csv")

# 1. DROP the irrelevant column :
#df = df.drop(columns=["Legendary", "Weight"])


# 2(a). handles the missing data : (dropna: is used to drop not available values)
# df = df.dropna(subset=["Type2"])
# 2(b). it fills the not available values : (fillna)
# df = df.fillna({"Type2" :  "not available"})

# 3. Fix inconsistent values :
# df["Type2"] = df["Type2"].replace({"Flying" : "FLYING",
#                                "Water": "WATER"})

# 4. Standardize Text :
# df["Type1"] = df["Type1"].str.upper()

# 5. Fix data Types :
df["Legendary"] = df["Legendary"].astype(bool)

# 6. Remove Duplicates :
# df= df.drop_duplicates()


print(df.to_string())