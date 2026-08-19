import numpy as np

# FILTERING : it refers to the process of selecting elements
# from an array that match a given condition .

ages =np.array([[22],[25],[18],[9],[15],[45],[72],[51],[33],[31],
           [1],[21],[34],[47],[58],[62],[79],[84],[90],[11]])

teenagers = ages[ages < 18]
adults = ages[(ages > 18) & (ages < 60)]
seniors = ages[ages >= 60]
even= ages[ages % 2 == 0]
odd = ages[ages % 2 != 0]
print(teenagers)
print()
print(adults)
print()
print(seniors)
print()
print(even)
print()
print(odd)
print()
adult = np.where(ages >= 18, ages,-1)
print(adult.flatten())
