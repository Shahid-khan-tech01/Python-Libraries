import pandas as pd

#  SERIES : It is a Practice_pandas 1-dimensional array that can hold any data type.
#              Think of a single column in a Spread sheet(1-Dimensional)

apart = [100, 102, 104, 106]

series = pd.Series(apart, index=['a', 'b', 'c', 'd'])
series.loc['a'] = 200
print(series.loc['a'])
print()
print(series.iloc[1])

print(series[series >= 200])
print()
print(series.index)
print()

print(series[series < 200])
print()

calories = {"Day 1" : 2000, "Day 2": 2250, "Day 3": 3000, "Day 4": 3500}

print(pd.Series(calories))
print()

decimals = [3.14, 4.56, 7.78, 56,6]
print(pd.Series(decimals))
print()

boolean = [True, False, False, True]
print(pd.Series(boolean))