# BROADCASTING :
#   - it allows the Practice_Numpy to perform operations on array.
#   - with different shapes and virtually expanding dimensions.
#   - So they match the larger array shape.

#  -  The dimension have the same size.
#       OR
#  -  One of the dimensions has the size of 1.


import numpy as np

array1 = np.array([[1,2,3,4,5,6,7,8,9,10]])
array2 = np.array([[1],[2],[3],[4],[5],[6],[7],[8],[9],[10]])
print(array1.shape)
print(array2.shape)
print()
print(array1 * array2)