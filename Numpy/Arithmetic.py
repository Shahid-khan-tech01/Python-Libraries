import numpy as np

#  SCALAR ARITHMETIC (Scalar means a single value or operation):
array1 = np.array([1,2,3])
array2 = np.array([4,5,6])
#    1.For adding elements in the list:
print(array1 + 1)
#    2.For subtracting elements in the list:
print(array1 - 2)
#    3.For multiplying elements in the list:
print(array1 * 3)
#    4.For dividing elements in the list:
print(array1 / 4)
#    5.For squaring elements in the list:
print(array1 ** 5)
print()
print("******************** Scalar ***********************")
print()

#   VECTORIZED MATH FUNCTIONS :

#    1.For square root value:
print(np.sqrt(array1))
#    2. For rounding off the numbers:
print(np.round(array1))
#    3.For lowest decimal value:
print(np.ceil(array1))
#    4.For highest decimal value:
print(np.floor(array1))
#    5.For finding the radius of the circle:
print(np.pi * array1 ** 2)
print()
print("******************* Vectorized *********************")
print()


#   ELEMENT-WISE ARITHMETIC:

#    1.For adding the corresponding elements of 2 lists:
print(array1 + array2)
#    2.For subtracting the corresponding elements of 2 lists:
print(array1 - array2)
#    3.For multiplying the corresponding elements of 2 lists:
print(array1 * array2)
#    4.For dividing the corresponding elements of 2 lists:
print(array1 / array2)
#    5.For squaring the corresponding elements of 2 lists:
print(array1 ** array2)
print()
print("****************** Elementwise ********************")
print()

#  COMPARISON OPERATORS:
scores = np.array([50,60,70,0,80,90,100])
print(scores == 0)
print(scores >= 0)
print(scores < 0)
print(scores != 0)
