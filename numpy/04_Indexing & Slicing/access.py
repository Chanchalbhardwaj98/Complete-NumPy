# indexing - selecting specific elements from an array
# array[index] for 1D array
# array[row, column] for2D array

import numpy as np

# 1D array indexing
arr = np.array([10, 20, 30, 40, 50])

print("element at index 0:", arr[0])
print(arr[2])   # access 2nd element
print(arr[-1]) # access ;ast element

# 2D array indexing
data = np.array ([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]])
print(data[0:2, 1:3])    # rows 0 & 1 columns 1 & 2
print(data[:, 0:2])      # all rows and 1st two columns 
print(data[1:3,:])       # last two rows & all columns 

a = np.array([1,2,3,4])
b = a[1:3]
b[0] = 100
print(a)