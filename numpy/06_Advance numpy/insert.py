# np.insert(array, index, value, axis=None )
# array - original array
# index -
# value -  
# axis - None for 1D array, 0 for rows, 1 for columns in 2D array

import numpy as np 

arr = np.array([10, 20, 30, 40, 50, 60])
print("original array",arr)
new_arr = np.insert(arr, 2, 75)   # insert 75 at index 2
print("1D array after insertion:", new_arr)

