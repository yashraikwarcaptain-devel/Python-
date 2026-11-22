import numpy as np
list1=np.array([1,2,3])
list2=np.array([1,2,3])
result=list1+list2
print(result)

#
arr=np.array([10,20,30])
multi=arr*3
print(multi)

#deleting
arra=np.array([10,20,30])
dele=np.delete(arra,2)
print(dele)

#2d deleting
arrar=np.array([[10,20,30],[3,4,5]])
delet=np.delete(arrar,0,axis=0)
print(delet)

