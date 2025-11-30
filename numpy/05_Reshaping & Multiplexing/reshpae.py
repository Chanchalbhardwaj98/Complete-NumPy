# reshape(rows,columns)  specify new shape only if dimensions match

import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60, ])
reshaped_arr = arr.reshape(2,3)   # 2rows , 3 columns
print(reshaped_arr)

