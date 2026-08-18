# For printing of multidimensional arrays
import numpy
import numpy as np

array = np.array([[['A','B','C'],['D','E','F'],['G','H','I']],
                 [['J','K','L'],['M','N','O'],['P','Q','R']],
                 [['S','T','U'],['V','W','X'],['Y','Z','-']]])

# To print the no.of dimensions:  print(array.ndim)
# To print the shape of the arrays: print(array.shape)

word = array[0,1,2] + array[0,0,0] + array[1,1,1]
print(word)