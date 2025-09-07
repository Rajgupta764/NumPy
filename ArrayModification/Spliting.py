# splting in numpy
import numpy as np

a = np.array([1, 2, 3, 4, 5, 6])
b = np.array([7, 8, 9, 10, 11, 12])

c = np.split(a, 3)
print(c)  # Output: [array([1, 2]), array([3, 4]), array([5, 6])]

d = np.split(b, 2)
print(d)  # Output: [array([7, 8, 9]), array([10, 11, 12])]

# spltting in 2d array
e = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])
f = np.array([[13, 14, 15], [16, 17, 18], [19, 20, 21], [22, 23, 24]])

g = np.split(e, 2, axis=0)
print(g)  # Output: [array([[1, 2, 3], [4, 5, 6]]), array([[7, 8, 9], [10, 11, 12]])]

# please give me answer does it will only work on the even number of elements in the array or not 
