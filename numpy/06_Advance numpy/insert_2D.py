# np.insert() - insert elements at specific position into an array

import numpy as np

arr_2D = np.array([[1,2], [3,4]])
print("Original array", arr_2D)

# insert a new row at index 1

new_arr_2D = np.insert(arr_2D, 1, [5,6], axis=0)
print("new row at index 1",new_arr_2D)

# insert a new column at index 1

new1_arr_2D= np.insert(arr_2D,1, [5,6], axis =1)
print("new column at index 1",new1_arr_2D)


new2_arr_2D= np.insert(arr_2D,1, [5,6], axis =None)
print("if index value is None",new2_arr_2D)    # create flatten version
