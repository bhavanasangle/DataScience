import numpy as  np

# 1D

a = np.array([20,10,99,30,100])
a
# find max number
print(a.max())

#find min number
a.min()
print(a.min())

# how many elements present
a.size
print(a.size)

# array dimension
a.ndim
print(a.ndim)

print(type(a))
#numpy.ndarray

b = np.array([[10,20,1],
              [-1,5,9],
              [7,40,2]])
b
b.ndim
print(b.ndim)

# to check number of rows and column
b.shape  # (rows,column)

# addition of all elements
print(b.sum())

# columnwise addition
print(b.sum(axis=0))

# row-wise addition
print(b.sum(axis=1))

#Assignment b.min(), b.max, b.mean, b.std
b.min() #finds min number from array
print(b.min())

b.max() #finds max number from array
print(b.max())

b.std()
print(b.std())

b.mean()
print(b.mean())

