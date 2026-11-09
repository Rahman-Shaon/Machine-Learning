
import numpy as np
import matplotlib.pyplot as plt

# Create w and b values
w = np.linspace(-10, 10, 100)
b = np.linspace(-10, 10, 100)

# Create grid
W, B = np.meshgrid(w, b)

# Simple convex cost surface
J = W**2 + B**2

# Create 3D graph
fig = plt.figure(figsize=(9, 7))

ax = fig.add_subplot(111, projection="3d")

# Draw the surface
ax.plot_surface(W, B, J, cmap="viridis")

# Labels
ax.set_xlabel("Weight (w)")
ax.set_ylabel("Bias (b)")
ax.set_zlabel("Cost J(w,b)")

ax.set_title("Convex Cost Surface - Soup Bowl")

plt.show()
