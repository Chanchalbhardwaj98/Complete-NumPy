# Arithmetic operations on NumPy arrays

import numpy as np

import numpy as np

a = np.array([10, 20, 30, 40])
b = np.array([1, 2, 3, 4])

print("Arithmetic Operations:")
print(a + b)   # [11 22 33 44]
print(a - b)   # [ 9 18 27 36]
print(a * b)   # [10 40 90 160]
print(a / b)   # [10. 10. 10. 10.]
print(a // b)  # [10 10 10 10]
print(a % b)   # [0 0 0 0]
print(a ** 2)  # [ 100  400  900 1600]


# (Relational) Comparison operations on NumPy arrays

print("Comaprison Operations:")
print(a > b)    # [ True  True  True  True]
print(a == 20)  # [False  True False False]
print(a != 10)  # [False  True  True  True]
print(a <= 30)  # [ True  True  True False]
print(a >= b)   # [ True  True  True  True]


# Logical operations on NumPy arrays

print("Logical Operations:")

x = np.array([True, False, True, False])
y = np.array([True, True, False, False])

print(np.logical_and(x, y))  # [ True False False False]
print(np.logical_or(x, y))   # [ True  True  True False]
print(np.logical_not(x))     # [False  True False  True]
print(np.logical_xor(x, y))  # [False  True  True False]

# Bitwise operations on NumPy arrays

print("Bitwise Operations:")

p = np.array([10, 20, 30])
q = np.array([5, 15, 25])

print(p & q)   # Bitwise AND
print(p | q)   # Bitwise OR
print(~p)      # Bitwise NOT
print(p ^ q)   # Bitwise XOR
print(p << 1)  # Left shift (multiply by 2)
print(p >> 1)  # Right shift (divide by 2)

