# Operators
# + ,-,*,/,//,**,%

import numpy as np

ar_1d = np.array([1, 2, 3, 4, 5])

print("Original Array:", ar_1d)
print("Addition (ar_1d + 2):", ar_1d + 2)
print("Subtraction (ar_1d - 2):", ar_1d - 2)
print("Multiplication (ar_1d * 2):", ar_1d * 2)
print("Division (ar_1d / 2):", ar_1d / 2)
print("Floor Division (ar_1d // 2):", ar_1d // 2)
print("Exponentiation (ar_1d ** 2):", ar_1d ** 2)
print("Modulus (ar_1d % 2):", ar_1d % 2)


# Aggregate Functions
#.sum(), np.sum(), mean(), np.mean(), std(), np.std(), var(), np.var(), min(), np.min(), max(), np.max()

print("\nSum (ar_1d.sum()):", ar_1d.sum())
print("Sum (np.sum(ar_1d)):", np.sum(ar_1d))
print("Mean (ar_1d.mean()):", ar_1d.mean())
print("Mean (np.mean(ar_1d)):", np.mean(ar_1d))
print("Standard Deviation (ar_1d.std()):", ar_1d.std())
print("Standard Deviation (np.std(ar_1d)):", np.std(ar_1d))
print("Variance (ar_1d.var()):", ar_1d.var())
print("Variance (np.var(ar_1d)):", np.var(ar_1d))
print("Minimum (ar_1d.min()):", ar_1d.min())
print("Minimum (np.min(ar_1d)):", np.min(ar_1d))
print("Maximum (ar_1d.max()):", ar_1d.max())
print("Maximum (np.max(ar_1d)):", np.max(ar_1d))
print("Index of Minimum (ar_1d.argmin()):", ar_1d.argmin())
print("Index of Maximum (ar_1d.argmax()):", ar_1d.argmax())

