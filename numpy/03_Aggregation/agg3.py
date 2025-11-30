import numpy as np

data = np.array([[10, 20, 30],
                 [40, 50, 60],
                 [70, 80, 90]])

print("sum by columns",np.sum(data, axis=0))      # Sum by columns
print("sum by rows",np.sum(data, axis=1))      # Sum by rows 
print("mean by columns",np.mean(data, axis=0))
print("mean by rows",np.mean(data, axis=1))
