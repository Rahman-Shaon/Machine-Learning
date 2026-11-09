import numpy as np

w = np.array([1, 2, 3, 4, 5])
b = 4
x = np.array([9, 8, 7, 6, 5])

n = int(input())

f = 0

for i in range(n):
    f = (f + w[i] * x[i])

f = f + b

print("Value of f with for loop : ",f)


f = 0

f = np.dot(w,x) + b


print("Value with dot product : ", f)