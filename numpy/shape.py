#shape of array
import numpy as np
arr=np.array([[2,3,4],[5,4,1]])
print(arr.shape)

#size of array

size=np.array([[2,3,4],[5,4,1]])
print(arr.size)

#number of dimention checker

dim=np.array([[[2,3,4],[5,4,1]]])
print(arr.ndim)

#data type

type=np.array([[2,3,4],[5,4,1]])
print(arr.dtype)

#conversion type

convert=np.array([[2.5,3.5,4.3],[5.3,4.4,1.5]])
print(convert.astype(int))
print(convert.dtype)

