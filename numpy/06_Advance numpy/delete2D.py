import numpy as np

arr_2d = np.array([[10, 20, 30], [40, 50, 60]])

new_arr_2d = np.delete(arr_2d, 0, axis=0) # delete first row
print("original array", arr_2d)
print("array after deletion", new_arr_2d)

new1_arr_2d = np.delete(arr_2d, 1, axis=0) # delete second row
print("array after deletion of second row", new1_arr_2d)

new3_arr_2d = np.delete(arr_2d, 0, axis=1) # delete first column
print("original array", arr_2d)
print("array after deletion of first column", new3_arr_2d)

new4_arr_2d = np.delete(arr_2d, 1, axis=1) # delete second column
print("array after deletion of second column", new4_arr_2d)