
import numpy as np
import matplotlib.pyplot as plt


# Training data
x_train = np.array([1.0, 2.0])
y_train = np.array([300.0, 500.0])


# Cost function
def compute_cost(x, y, w, b):

    m = len(x)
    cost_sum = 0

    for i in range(m):
        prediction = w * x[i] + b
        cost_sum += (prediction - y[i]) ** 2

    return cost_sum / (2 * m)


# Keep bias fixed
b = 100

# Generate different values of w
w_values = np.arange(0, 401, 10)

# Store calculated costs
cost_values = []

for w in w_values:
    cost = compute_cost(x_train, y_train, w, b)
    cost_values.append(cost)


# Draw the graph
plt.plot(w_values, cost_values)

# Mark the minimum point
plt.scatter(200, 0, color="red", s=80,
            label="Minimum Cost")

plt.xlabel("Weight (w)")
plt.ylabel("Cost J(w,b)")
plt.title("Cost Function Visualization")

plt.legend()
plt.grid(True)

plt.show()
