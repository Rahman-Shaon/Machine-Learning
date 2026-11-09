
import numpy as np

# Our training data
x_train = np.array([1.0, 2.0])
y_train = np.array([300.0, 500.0])


# Function to calculate cost
def compute_cost(x, y, w, b):

    m = x.shape[0]
    cost_sum = 0

    for i in range(m):

        # Step 1: Calculate prediction
        f_wb = w * x[i] + b

        # Step 2: Calculate squared error
        cost = (f_wb - y[i]) ** 2

        # Step 3: Add error to total
        cost_sum = cost_sum + cost

        print(f"House {i+1}")
        print(f"Actual price: {y[i]}")
        print(f"Predicted price: {f_wb}")
        print(f"Squared error: {cost}")
        print("---------------------")

    # Step 4: Calculate final cost
    total_cost = (1 / (2 * m)) * cost_sum

    return total_cost


# Try different parameters
w = 100
b = 100

result = compute_cost(x_train, y_train, w, b)

print("Final Cost:", result)
