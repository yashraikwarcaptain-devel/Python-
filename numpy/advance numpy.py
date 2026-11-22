#inserion  [array,index,value,asix=none]
#array=original data
#index=
#value=
#axis=
#axis =0,row-wise
#1 column wise
import numpy as np
arr=np.array([1,2,3,4,5,6])
print(arr)
newarr=np.insert(arr,2,100)
print(newarr)

#insertion of a row in 2d 

import numpy as np
arra=np.array([[1,2,3],[4,5,6]])
print(arra)
newarra=np.insert(arra,1,[5,6],axis=1)
print(newarra)

#adding column or other is append use
ar=np.array([1,2,3,4,5,6])
newar=np.append(ar,[7,8,9,0])
print(newar)

#for joining and concatinate 

arr2=np.array([1,2,3,4,5,6])
arr1=np.array([4,5,6,7,8,9])
concat=np.concatenate((arr1,arr2))
print(concat)

#deleting function

arraydel=np.array([1,2,3,4,5,6])
print(arraydel)
dele=np.delete(arraydel,0)
print(dele)


#deleting function 2d array delete whole row 

arraydel1=np.array([[1,2,3],[4,5,6]])
print(arraydel1)
dele=np.delete(arraydel1,0,axis=0)
print(dele)

#for row wise vstack()
# for cloumn wise hstack()
ar1=np.array([1,2,3])
ar2=np.array([4,5,6])
print(np.vstack((ar1,ar2)))
print(np.hstack((ar1,ar2)))