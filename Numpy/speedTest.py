# List vs numpy array Multiplication or Dot product
import numpy as np
from timeit import default_timer as timer

a = np.random.randn(1000)
b = np.random.randn(1000)

A = list(a)
B = list(b)

T = 1000

def dot1():
    dot = 0
    for i in range(len(A)):
        dot += A[i]*B[i]
    return dot

def dot2():
    return np.dot(a,b)

start = timer()
for t in range(T):
    dot1()
end = timer()
t1 = end-start

start = timer()
for t in range(T):
    dot2()
end = timer()
t2 = end-start

print("List Time:", t1)
print("np.Dot time:", t2)
print("ratio", t1/t2)

# List Time: 0.15704640001058578
# np.Dot time: 0.0011100000119768083
# ratio 141.4832417261875

# Hence List is 100-180 times slower than numpy array