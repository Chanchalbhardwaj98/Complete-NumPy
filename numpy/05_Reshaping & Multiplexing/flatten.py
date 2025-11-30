# .ravel() - views and flattens array to 1D
# .flatten()- returns a copy

import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])
arr_2d = np.array([[1,2,3], [4,5,6]])
print("ravel",arr_2d.ravel())
print("flatten",arr_2d.flatten())