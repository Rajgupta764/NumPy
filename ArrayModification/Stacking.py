# stacking in numpy
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

c = np.stack((a, b), axis=0)
print(c)  # Output: [[1 2 3] [4 5 6]]

# stacking in rows wise and columns wise 
d = np.array([[1, 2], [3, 4]])
e = np.array([[5, 6], [7, 8]])

f = np.stack((d, e), axis=0)
print(f)  # Output: [[[1 2] [3 4]] [[5 6] [7 8]]]

# horizontal stacking and vertical stacking 
g = np.hstack((d, e))
print(g)  # Output: [[1 2 5 6] [3 4 7 8]]

h = np.vstack((d, e)) 
print(h)  # Output: [[1 2] [3 4] [5 6] [7 8]]