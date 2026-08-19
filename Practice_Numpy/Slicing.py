# Slicing is used to select the data items in the arrays

import numpy as np

array = np.array([[1,2,3,4],
                 [5,6,7,8],
                 [9,10,11,12],
                 [13,14,15,16]])

# array[start:end:step]

#  print(array[0:4:1])

# It selects the data elements of the tuple: print(array[2,1])


print(array[0:,:3])
print()
print(array[0:,:])