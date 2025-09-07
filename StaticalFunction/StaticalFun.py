# what is statical function in numpy please explain with example
# Statistical functions in Numpy are used to perform various statistical operations on arrays, such as calculating the mean, median, standard deviation, variance, and more. These functions help in analyzing and summarizing data efficiently.
# Here are some commonly used statistical functions in Numpy along with examples:
# mean: The mean function calculates the average value of all elements in an array. It is often used to calculate the central tendency of a dataset.
# median: The median function calculates the middle value of a sorted array. It is useful for identifying the central value when the data is not normally distributed.
# std: The standard deviation function calculates the spread or variability of a dataset. It provides a measure of how much the values in the array deviate from the mean.
# var: The variance function calculates the spread or variability of a dataset. It provides a measure of how much the values in the array deviate from the mean.
# corrcoef: The correlation coefficient function calculates the correlation between two arrays. It is useful for analyzing the relationship between two variables.
# cov: The covariance function calculates the covariance between two arrays. It is useful for analyzing the relationship between two variables.
# corrcoef: The correlation coefficient function calculates the correlation between two arrays. It is useful for analyzing the relationship between two variables.
import numpy as np

a = np.array([1, 2, 3, 4, 5])
print(np.mean(a))  # Output: 3.0
print(np.median(a))  # Output: 3.0
print(np.std(a))  # Output: 1.4142135623730951
print(np.var(a))  # Output: 2.0

# how to measure variance
# Variance is a statistical measure that quantifies the spread or variability of a dataset. It is calculated as the average of the squared differences between each data point and the mean of the dataset.
# The formula for variance (σ²) is:
# σ² = 1/N * Σ(x_i - μ)2
# where N is the number of data points, x_i is the ith data point, and μ is the mean of the dataset.
# The higher the variance, the more spread out the data is from the mean.