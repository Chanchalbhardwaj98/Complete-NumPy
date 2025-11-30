# astype() -changing data type of array

import numpy as np

arr =np.array([1.2, 3.5, 8.6, 7.9])
print("Original array:")
print(arr)
print(arr.dtype)

int_arr = arr.astype(int)
print("Array after converting to int:")
print(int_arr)
print(int_arr.dtype)
