# Aggregation in 2D arrays

import numpy as np

data = np.array([[1, 2, 3],
                 [4, 5, 6]])

print("Sum of all:", np.sum(data))        # 21
print("Sum by rows:", np.sum(data, axis=1))  # [6 15]
print("Sum by cols:", np.sum(data, axis=0))  # [5 7 9]

print("Max by row:", np.max(data, axis=1))   # [3 6]
print("Min by col:", np.min(data, axis=0))   # [1 2 3]
print("Mean of all:", np.mean(data))        # 3.5