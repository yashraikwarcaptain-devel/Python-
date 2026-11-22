import numpy as np
arr =np.array([1,2,np.nan,4,np.nan,6])
print(np.isnan(arr))
print(np.nan==np.nan)

#to replace value of np.nan(array,nan=value)
arra =np.array([1,2,np.nan,4,np.nan,6])
cleaned=np.nan_to_num(arra)
print(cleaned)

#infinity no. =np.isinf()
ar =np.array([1,2,np.inf,4,np.inf,6])
print(np.isinf(ar))

