import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

combined1 = np.vstack((a, b))   # vertically stack
print("vertically stcak\n")
print(combined1)

combined2 = np.hstack((a, b))      # horizontally stcak
print("Horizontally stack\n")
print(combined2)

combined3 = np.column_stack((a, b))      # column stack
print("column stcak\n")
print(combined3)


# depth stack multiplexing
print("Depth stcaking 3D Multiplexing\n")
c = np.array([[1, 2],
              [3, 4]])

d = np.array([[5, 6],
              [7, 8]])

combined3 = np.dstack((a, b))
print(combined3)


# Multiplex and Demultiplex

p = np.array([1, 2, 3])
q = np.array([4, 5, 6])

# Multiplex (combine)
mux = np.column_stack((p, q))
print("Multiplexed Array:\n", mux)

# Demultiplex (split)
demux = np.hsplit(mux, 2)
print("\nDemultiplexed Arrays:")
print(demux[0].flatten())  # [1 2 3]
print(demux[1].flatten())  # [4 5 6]
