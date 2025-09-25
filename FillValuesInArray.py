import numpy as np

#fill zeros in array
arr = np.zeros((3,4))
print("Array filled with zeros:")
print(arr)

#fill ones in array Rows and Columns
arr_ones = np.ones((2,3))   
print("\nArray filled with ones:")
print(arr_ones)

#fill any specific value in array
arr_full = np.full((2,3), 7)
print("\nArray filled with 7:")
print(arr_full)