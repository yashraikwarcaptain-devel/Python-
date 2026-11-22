#(start,stop,step)
#also (start,end)
import numpy as np
arr=np.array([1,2,3,4,5,6])
print(arr[1:4])
#start to specific end 
print(arr[:4])
#start from to end
print(arr[2:])
#step skip
print(arr[::2])
#reverse
print(arr[::-1])


#splitting array
"""
np.split()
equal
np.hsplit()
np.vsplit()
"""
print(np.split(arr,2))