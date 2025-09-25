import numpy as np
ar_2d= np.array([[1,2,3],[4,5,6]])
print("2D Array:\n",ar_2d)

# Shape property
print("Shape of array:",ar_2d.shape)

# Size property
print("Size of array:",ar_2d.size)

# Dimension property
print("Dimension of array:",ar_2d.ndim)

# Data type property
print("Data type of array elements:",ar_2d.dtype)

#convert data type
ar_float = ar_2d.astype(float)
print("Array with float data type:\n",ar_float)
print("Data type of new array elements:",ar_float.dtype)
