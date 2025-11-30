# BroadCasting - allows you to perform arithmetic operations(like add, sub, etc.) on arrays of different shapes without expicitly without explicitly reshaping them.
# without using loops 

import numpy as np 

prices = np.array([100, 200, 300])

discount = 10 # scaler single value

final_prices = prices - (prices * discount/100)

print(final_prices)

# Rules of broadCasting

# 1. Matching dimensions (same shape)
# 2. Expanding single elements
# 3. Incompatible shapes 
