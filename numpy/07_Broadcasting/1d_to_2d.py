import numpy as np

matrix = np.array([[1,2,3], [4,5,6]])
vector = np.array([10,20,30])

result = matrix + vector 
print(result)


# simple broadcasting
a = np.array([1, 2, 3])
b = 2

print(a + b)



# 2D +1D array
print("2D+1D array\n")
arr_2d = np.array([[10, 20, 30],
                   [40, 50, 60]])

arr_1d = np.array([1, 2, 3])

print(arr_2d + arr_1d)


# Column Broadcasting
print("Column Broadcasting\n")
arr1_2d = np.array([[10, 20, 30],
                   [40, 50, 60],
                   [70, 80, 90]])

column = np.array([[1],
                   [2],
                   [3]])

print(arr1_2d + column)


#Multiplying Matrix by a Scalar
print("Multiplying Matrix by a Scalar")
arr1 = np.array([[1, 2, 3],
                [4, 5, 6]])

print(arr1 * 10)


# Different Dimensions
print("Different Dimensions")
A = np.array([[1], [2], [3]])  # Shape (3,1)
B = np.array([10, 20, 30])     # Shape (3,)

print(A * B)


