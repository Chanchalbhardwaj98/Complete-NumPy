# stacking - combine multiple arrays along a new axis (vertically or horizontally)

# vstack() - vertical stacking row-wise
# hstack() - horizontal stacking column-wise

import numpy as np

arr1 = np.array([1,2,3])
arr2 = np.array([4,5,6])

print(np.vstack((arr1, arr2)))  # vertically stack

arr3 = np.hstack((arr1, arr2))     # horizontally stack
print(arr3)