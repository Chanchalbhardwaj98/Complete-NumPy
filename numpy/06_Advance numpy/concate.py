# np.concatenate((array1, array2, ...., axis=))
# if axis=0 > vertical stacking
# if axis=1 > horizontal stacking

import numpy as np

arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])

arr3 = np.concatenate(((arr1, arr2,)), axis=0)
print(arr3)