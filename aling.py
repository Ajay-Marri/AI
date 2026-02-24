# Matrix Concepts → NumPy (Real-time)

import numpy as np  # Import NumPy

v = np.array([2, 3])  # Vector

print(v.shape)

print(np.linalg.norm(v))  # Vector length (norm)

print('-----------------------------------------------------------')

# 5️⃣ Dot product (vector × vector)
a = np.array([1, 2])
b = np.array([3, 4])

np.dot(a, b)

print('-----------------------------------------------------------')

# 6️⃣ Cosine similarity
cos_sim = np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
)

print('-----------------------------------------------------------')

# 7️⃣ Matrix (2D table)
A = np.array([
    [1, 2],
    [3, 4]
])

print(A.shape)

print('-----------------------------------------------------------')

# 8️⃣ Matrix addition

B = np.array([
    [5, 6],
    [7, 8]
])

A + B

# Rule: same shape

print('-----------------------------------------------------------')

# 🔟 Matrix multiplication (IMPORTANT)
A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

print(A @ B)
# OR
print(np.matmul(A, B))

print('-----------------------------------------------------------')

# Rule: A columns = B rows or A rows =B colums

# 1️⃣1️⃣ Identity matrix

I = np.eye(2)
print(I)
print(A @ I)

print('----------------------Transpose-------------------------------------')

# 1️⃣2️⃣ Transpose

import numpy as np

A = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(A.T)

print('-----------------------------------------------------------')

# 1️⃣3️⃣ Determinant (2×2 or more)

import numpy as np

A = np.array([
    [2, 1],
    [5, 3]
])

print(np.linalg.det(A))

C = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print(np.linalg.det(C))

print('-----------------------------------------------------------')

# 1️⃣4️⃣ Inverse (2×2 concept applies)

A = np.array([
    [2, 1],
    [5, 3]
])

print(np.linalg.det(A))
print(np.linalg.inv(A))
print(A @ np.linalg.inv(A))

print('-----------------------------------------------------------')

A = np.array([[1, 2, 3],
              [2, 4, 6],
              [3, 6, 9]])

print(np.linalg.matrix_rank(A))

# All rows depend on first.
#
# Rank = 1
#
# Determinant = 0
#
# 👉 No inverse

import numpy as np

C = np.array([[1, 2, 3],
              [2, 4, 6],
              [3, 6, 9]])

np.linalg.inv(C)

print('-----------------------------------------------------------')
