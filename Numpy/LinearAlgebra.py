import numpy as np

# a = np.array([[1,2],[3,4]])
# eigenvalues, eigenvectors = np.linalg.eig(a)

# print(eigenvalues)
# print(eigenvectors) #column vector

# # e_vec * e_val = A * e_vec
# b = eigenvectors[:,0] * eigenvalues[0]
# print(b)
# c = a @ eigenvectors[:,0]
# print(c)

# # to compare
# print(np.allclose(b,c))


# Question to Solve 
a = np.array([[1,1],[1.5,4.0]])
b = np.array([2200, 5050])

# x = np.linalg.inv(a).dot(b)
# print(x)
# OR Below one is Quite Fast

x = np.linalg.solve(a,b)
print(x)
