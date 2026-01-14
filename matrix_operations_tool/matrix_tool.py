import numpy as np

def add_matrices(A, B):
    return np.add(A, B)

def multiply_matrices(A, B):
    return np.matmul(A, B)

def transpose_matrix(A):
    return np.transpose(A)

def inverse_matrix(A):
    try:
        return np.linalg.inv(A)
    except np.linalg.LinAlgError:
        return "Matrix is not invertible"

# ---------- Example Usage ----------
print("===== Matrix Operations Tool =====\n")

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrix A:\n", A)
print("Matrix B:\n", B)

print("\n1️⃣ Addition:\n", add_matrices(A, B))
print("\n2️⃣ Multiplication:\n", multiply_matrices(A, B))
print("\n3️⃣ Transpose of A:\n", transpose_matrix(A))
print("\n4️⃣ Inverse of A:\n", inverse_matrix(A))
