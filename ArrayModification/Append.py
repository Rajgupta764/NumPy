# append elements to an array
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

c = np.append(a, b)
print(c)  # Output: [1 2 3 4 5 6]

# concatinate two 2d arrays
d = np.array([[1, 2], [3, 4]])
e = np.array([[5, 6], [7, 8]])

f = np.concatenate((d, e), axis=0)
print(f)  # Output: [[1 2] [3 4] [5 6] [7 8]] 