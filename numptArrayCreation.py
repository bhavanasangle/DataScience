#Different ways to creating numpy arrays

import numpy as np

# numpy array with random numbers
np.random.random(5)
print(np.random.random(5))

#2D array
np.random.random((5,3))
print(np.random.random((5,3)))

#3D array
# 3D (block,row,column)
#result  collection of 2D

np.random.random((2,2,2))
print(np.random.random((2,2,2)))

# Generate array with sequnce of numbers
c = np.arange(24)
print(c)

c.size
print(c.size)

# convert from 1D to 2D
# use reshape()---> TEMP
# 6x4, 8x3, 12x2,1x24
c.reshape((6,4))
print(c.reshape((6,4)))
print(c)

# resize() used for parmnt. changes in dimension
c.resize((3,8))
print(c)

c.shape
print(c.shape)

# convert nD to 1D--> use ravel()--> TEMP
c.ravel()
print(c.ravel())

