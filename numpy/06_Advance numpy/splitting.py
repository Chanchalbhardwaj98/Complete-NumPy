# np.split() - divide or splits array in equal background
# np.hsplit() - horizontally split
# np.vsplit() - vertically split

import numpy as np

arr = np.array([10, 20, 30 ,40, 50, 60])
print(np.split(arr, 2))

print(np.hsplit(arr, 3))

arr2 = np.array([[10,20,30], [40,50,60]])
print(np.vsplit(arr2, 2))