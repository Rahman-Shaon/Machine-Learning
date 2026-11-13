import numpy as np
import time

a = np.zeros(5)

print(a)

a = np.zeros((5,))

print(a)


a = np.random.random_sample(4)
print(a)


a = np.arange(4)
print(a)

a = np.array([[1,2,3,4],
             [5,4,6,8]])
print(a)


print(a.shape)

print(a[-1][-1])

a = np.arange(10)
print(a[2:7:2])


b = -a
print(b)

b = np.sum(a)

print(b)

print(a.shape[0])


a = np.random.rand(10)

print(a)


a = np.random.rand(10000000)
b = np.random.rand(10000000)


tic = time.time()

c = np.dot(a, b)

toc = time.time()

print(1000 * (toc - tic))