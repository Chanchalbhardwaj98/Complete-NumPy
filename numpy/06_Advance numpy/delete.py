# np.delete(array, index, axis=None) - removes elements from an array at specific index and returns a new array
# axis=None for 1D array means dlt elements from flatten array,
#  0 for rows, 1 for columns in 2D array

import numpy as np
arr = np.array([10,20,30,40,50,60])
new_arr = np.delete(arr, 0)
print("Original array", arr)
print("Array after deletion", new_arr) 