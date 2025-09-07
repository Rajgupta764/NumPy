# Mathematical functions in numpy
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Trigonometric functions
c = np.sin(a)
print(c)  # Output: [0.84147098 0.90929743 0.14112098]

# how it is calculated
# The sine function is a mathematical function that calculates the sine of an angle (in radians).
# It takes an array of angles as input and returns an array of the corresponding sin values.
# The input array a contains angles in radians, and the output array c contains the corresponding sin values.
# For example:
# sin(1) ≈ 0.84147098
# why we use radians
# Radians are a unit of angular measure used in mathematics. They are preferred in many mathematical calculations because they provide a direct relationship between the angle and the arc length of a circle.
# In trigonometric functions like sine, cosine, and tangent, using radians simplifies the calculations and makes them more consistent with other mathematical concepts.
# If degrees were used instead, additional conversions would be necessary, which could introduce errors and complicate calculations.

# why we use sin function in numpy
# The sin function in Numpy is used to compute the sine of each element in an array. It is particularly useful in various applications such as physics, engineering, and computer graphics where trigonometric calculations are required.
# Using the Numpy sin function allows for efficient computation on large datasets and arrays, leveraging Numpy's optimized performance for numerical operations.
# REAL LIFE APPLICATIONS
# 1. Signal Processing: The sine function is used in signal processing to analyze and manipulate audio and other waveforms.
# 2. Physics Simulations: In physics, the sine function is used to model oscillatory motion, such as pendulums and waves.
# 3. Computer Graphics: The sine function is used in computer graphics to create smooth animations and transitions.
# 4. Engineering: In engineering, the sine function is used in various calculations, including structural analysis and electrical engineering.

