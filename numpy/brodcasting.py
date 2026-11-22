import numpy as np
prices=np.array([100,200,300,400])
discount=10
finalp=prices-(prices*discount/100)
print(finalp)    

#expanding single element
arr=np.array([10,20,30,40])
result=arr*2
print(result)

#1d to 2d match dimension
matrix=np.array([[1,2,3],[4,5,6]])
vec=np.array([1,2,3])
results=matrix+vec
print(results)

#incompatible error

# arr1=np.array([[1,2,3],[4,5,6]])
# arr2=np.array([2,4])
# reus=arr1+arr2
# print(reus) <-for this use reshaping 

