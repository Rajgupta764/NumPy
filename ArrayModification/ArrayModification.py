# array modification in numpy
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# INSERTING ELEMENTS
# You can insert elements into an array using the np.insert() function. This function takes three arguments: the array, the index where you want to insert the element, and the value to be inserted.
a_inserted = np.insert(a, 1, 10)  # Insert 10 at index 1
print(a_inserted)  # Output: [ 1 10  2  3]

# DELETING ELEMENTS
# You can delete elements from an array using the np.delete() function. This function takes two arguments: the array and the index of the element to be deleted.
a_deleted = np.delete(a, 1)  # Delete element at index 1
print(a_deleted)  # Output: [1 3] 

# creating a 2d array
b_2d = np.array([[1, 2, 3], [4, 5, 6]])
print(b_2d)
# Output: [[1 2 3] [4 5 6]]
# Inserting an element in a 2D array
b_2d_inserted = np.insert(b_2d, 1, 10, axis=0)  # Insert a new row at index 1
print(b_2d_inserted)
# Output: [[ 1  2  3] [10 10 10] [ 4  5  6]]

# Deleting an element in a 2D array
b_2d_deleted = np.delete(b_2d, 1, axis=0)  # Delete the row at index 1
print(b_2d_deleted)
# Output: [[1 2 3] [4 5 6]]

