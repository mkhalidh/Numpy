# NumPy Basics with Examples

This guide demonstrates the **fundamental operations in NumPy**, including array creation, filling values, identity matrices, insertions, operations, aggregate functions, and array properties.

Each example contains **code, output, and explanation**.
At the end, comparison tables are included for quick revision.

---

## 1. Creating Arrays

### 1D Array

```python
import numpy as np
ar_1d = np.array([1, 2, 3, 4, 5])
print(ar_1d)
```

**Output:**

```
[1 2 3 4 5]
```

✅ **Explanation:**

- 1D arrays are simple lists converted into NumPy arrays.
- Useful for storing linear data like marks, scores, IDs, etc.

---

### 2D Array

```python
ar_2d = np.array([[1, 2, 3], [4, 5, 6]])
print(ar_2d)
```

**Output:**

```
[[1 2 3]
 [4 5 6]]
```

✅ **Explanation:**

- 2D arrays are like **matrices**.
- Data is stored in **rows × columns** format.

---

## 2. Fill Values in Arrays

```python
arr = np.zeros((3,4))
print(arr)

arr_ones = np.ones((2,3))
print(arr_ones)

arr_full = np.full((2,3), 7)
print(arr_full)
```

**Output:**

```
Zeros:
[[0. 0. 0. 0.]
 [0. 0. 0. 0.]
 [0. 0. 0. 0.]]

Ones:
[[1. 1. 1.]
 [1. 1. 1.]]

Full (7s):
[[7 7 7]
 [7 7 7]]
```

### Comparison Table

| Function     | Example             | Output Shape | Fills With |
| ------------ | ------------------- | ------------ | ---------- |
| `np.zeros()` | `np.zeros((3,4))`   | (3,4)        | 0          |
| `np.ones()`  | `np.ones((2,3))`    | (2,3)        | 1          |
| `np.full()`  | `np.full((2,3), 7)` | (2,3)        | Custom Val |

---

## 3. Identity Matrix

```python
ar_identity = np.eye(3)
print(ar_identity)
```

**Output:**

```
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
```

✅ **Explanation:**

- Identity matrix = Square matrix with `1`s on the diagonal, rest are `0`s.
- Used in **linear algebra**, e.g., solving equations.

---

## 4. Sequence of Arrays

```python
arr = np.arange(1,10,2)
print(arr)
```

**Output:**

```
[1 3 5 7 9]
```

✅ **Explanation:**

- `np.arange(start, stop, step)`
- Creates a sequence from **1 to 9 with step 2**.

---

## 5. Insert & Split Operations

```python
arr_2d = np.array([[1,2],[3,4]])
new_arr = np.insert(arr_2d,1,[5,6],axis=1)
print(new_arr)

arr = np.array([1,2,3,4,5,6])
print(np.split(arr,2))
```

**Output:**

```
[[1 5 2]
 [3 6 4]]

[array([1, 2, 3]), array([4, 5, 6])]
```

✅ **Explanation:**

- `np.insert()` inserts values at a given index.
- `np.split()` divides an array into sub-arrays.

---

## 6. Operations on Arrays

```python
ar_1d = np.array([1, 2, 3, 4, 5])
print("Addition:", ar_1d + 2)
print("Subtraction:", ar_1d - 2)
print("Multiplication:", ar_1d * 2)
print("Division:", ar_1d / 2)
print("Floor Division:", ar_1d // 2)
print("Exponentiation:", ar_1d ** 2)
print("Modulus:", ar_1d % 2)
```

**Output (shortened):**

```
Addition: [3 4 5 6 7]
Subtraction: [-1  0  1  2  3]
Multiplication: [ 2  4  6  8 10]
Division: [0.5 1.  1.5 2.  2.5]
Floor Division: [0 1 1 2 2]
Exponentiation: [ 1  4  9 16 25]
Modulus: [1 0 1 0 1]
```

### Comparison Table

| Operator | Example | Meaning        |
| -------- | ------- | -------------- |
| `+`      | `a+2`   | Add            |
| `-`      | `a-2`   | Subtract       |
| `*`      | `a*2`   | Multiply       |
| `/`      | `a/2`   | Divide         |
| `//`     | `a//2`  | Floor division |
| `**`     | `a**2`  | Power          |
| `%`      | `a%2`   | Remainder      |

---

### Aggregate Functions

```python
print("Sum:", np.sum(ar_1d))
print("Mean:", np.mean(ar_1d))
print("Std Dev:", np.std(ar_1d))
print("Var:", np.var(ar_1d))
print("Min:", np.min(ar_1d))
print("Max:", np.max(ar_1d))
print("Argmin:", ar_1d.argmin())
print("Argmax:", ar_1d.argmax())
```

**Output:**

```
Sum: 15
Mean: 3.0
Std Dev: 1.4142135623730951
Var: 2.0
Min: 1
Max: 5
Argmin: 0
Argmax: 4
```

✅ **Explanation:**

- `sum`, `mean`, `std`, `var` → statistics
- `min`, `max` → extreme values
- `argmin`, `argmax` → index of min/max

---

## 7. Properties of Arrays

```python
ar_2d= np.array([[1,2,3],[4,5,6]])
print("Shape:",ar_2d.shape)
print("Size:",ar_2d.size)
print("Dimensions:",ar_2d.ndim)
print("Data type:",ar_2d.dtype)

ar_float = ar_2d.astype(float)
print("Converted to float:\n", ar_float)
```

**Output:**

```
Shape: (2, 3)
Size: 6
Dimensions: 2
Data type: int64
Converted to float:
 [[1. 2. 3.]
 [4. 5. 6.]]
```

### Properties Table

| Property       | Example          | Meaning                  |
| -------------- | ---------------- | ------------------------ |
| `shape`        | `(2,3)`          | Rows × Columns           |
| `size`         | `6`              | Total elements           |
| `ndim`         | `2`              | Number of dimensions     |
| `dtype`        | `int64`          | Data type of elements    |
| `astype(type)` | `.astype(float)` | Convert to new data type |

---

# 📌 Summary

With these examples, you now understand:

✅ Creating arrays (1D, 2D)
✅ Filling arrays (zeros, ones, full)
✅ Identity matrices
✅ Sequences (`np.arange`)
✅ Insert & split arrays
✅ Arithmetic & aggregate operations
✅ Array properties

> Use this as a **mini NumPy handbook** 🚀
