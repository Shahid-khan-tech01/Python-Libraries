import pandas as pd

# DataFrames : A tabular data structures with rows and columns. (2-Dimensional)
#                    Similar to an Excel SpreadSheet.


Data = {"Name" : ["Ramesh", "Suresh", "Mukhesh"],
        "Age" : [21, 23, 25]}
df = pd.DataFrame(Data, index=["Bro1", "Bro2", "Bro3"])
print(df.loc["Bro1"])
print()
print(df.loc["Bro2"])
print()
print(df.loc["Bro3"])
print()

# add a new column :
df["Job"] = ["Chief","Cleaner","Supplier"]
print(pd.DataFrame(df))
print()

# add a new row :
new_row = pd.DataFrame([{"Name" : "Ganesh", "Age" : 24, "Job": "Engineer"}], index=["Bro4"])
df = pd.concat([df, new_row])
print(df)