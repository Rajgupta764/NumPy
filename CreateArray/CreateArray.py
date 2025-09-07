# Creating and manipulating arrays: Understanding how to create and manipulate arrays in Numpy, including creating 1D, 2D, and higher-dimensional arrays.
import numpy as np

# Create a 1D array
a = np.array([1, 2, 3])
print(a)  # Output: [1 2 3]

# Create a 2D array
b = np.array([[1, 2], [3, 4]])
print(b)  # Output: [[1 2] [3 4]]

# Create a 3D array
c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(c)  # Output: [[[1 2] [3 4]] [[5 6] [7 8]]]
print("Shape of a:", a.shape)  # Output: (3,)
print("Shape of b:", b.shape)  # Output: (2, 2)
print("Shape of c:", c.shape)  # Output: (2, 2, 2)
print("Data type of a:", a.dtype)  # Output: int64 (or int32 depending on the system)
print("Data type of b:", b.dtype)  # Output: int64 (or int32 depending on the system)
print("Data type of c:", c.dtype)  # Output: int64 (or int32 depending on the system)
print("Number of dimensions of a:", a.ndim)  # Output: 1
print("Number of dimensions of b:", b.ndim)  # Output: 2
print("Number of dimensions of c:", c.ndim)  # Output: 3

# Accessing elements
print("First element of a:", a[0])  # Output: 1
print("Second element of b:", b[1, 1])  # Output: 4
print("Last element of c:", c[-1, -1, -1])  # Output: 8
# in 3d array you used -1,-1,-1 what does it mean
# In a 3D array, using negative indices allows you to access elements from the end of each dimension. The index -1 refers to the last element, -2 refers to the second last element, and so on.
# So, in the case of c[-1, -1, -1]:
# - The first -1 refers to the last 2D array in the 3D array.
# - The second -1 refers to the last row in that 2D array.
# - The third -1 refers to the last element in the last row, which is the element at the bottom right corner of the 3D array.

# how to manipulate arrays
# You can manipulate arrays in Numpy using various operations such as reshaping, slicing, and indexing. Here are some examples:
a = np.array([1, 2, 3])
b = np.array([[1, 2], [3, 4]])
c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

# Reshaping
a_reshaped = a.reshape(1, 3)
print(a_reshaped)  # Output: [[1 2 3]]

# Slicing
a_sliced = a[1:]
print(a_sliced)  # Output: [2 3]

# Indexing
a_indexed = a[1]
print(a_indexed)  # Output: 2

