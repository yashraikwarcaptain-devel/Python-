#without data changing array without modification
import numpy as np
arr=np.array([1,2,3,4,5,6])
esape=arr.reshape(2,3)
print(esape)

#flattering array .rave()->view and .flatten()->copy

import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
print(arr.ravel())
print(arr.flatten())

