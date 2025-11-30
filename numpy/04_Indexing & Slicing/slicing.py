# slicing - extracting subsets of data from an array
# array[start:end:step] for 1D array            start to end -1
# array[row_start:row_end, col_start:col_end] for 2D array
# -ve step (-1) for reversed array

import numpy as np

arr = np.array([10, 20, 30 ,40, 50, 60, 80, 90])
print(arr[1:5])   # index 1 to 4
print(arr[:4])    # index 0 to 3
print(arr[::2])   # step 2   (every 2nd element)
print(arr[::-1])   # reversed array

# fancy indexing - selecting multiple elements using an array of indices

print(arr[[0, 2, 4]])   # elements at index 0, 2, 4