import numpy as np

# AGGREGATE FUNCTIONS: it summarizes data and typically return a single value

array = np.array([[1, 2, 3, 4, 5],
                        [6, 7, 8, 9, 10]])

# To the sum the all elements in array :
print(np.sum(array))
print()
# To finding the average mean :
print(np.mean(array))
print()
# To find the standard deviation :
print(np.std(array))
print()
# To find the variance :
print(np.var(array))
print()
# To find the minimum element in the array :
print(np.min(array))
print()
# To find the maximum element in the array :
print(np.max(array))
print()
# To find the place of the minimum value :
print(np.argmin(array))
print()
# To find the place of the maximum value :
print(np.argmax(array))
print()
# To sum the rows and columns separately : (rows=1 and cols=0)
print(np.sum(array, axis=0))
print()
print(np.sum(array, axis=1))
