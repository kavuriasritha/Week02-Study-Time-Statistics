import os
import numpy as np
import matplotlib.pyplot as plt

# Study hours and quiz marks
x = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0])
y = np.array([42, 48, 55, 62, 68, 74, 81, 88])

# Standardize inputs for stable gradient descent
x = (x - np.mean(x)) / np.std(x)
y = (y - np.mean(y)) / np.std(y)

# Three learning rates
learning_rates = [0.001, 0.01, 0.1]

iterations = 100
all_losses = {}

print("GRADIENT DESCENT COMPARISON")
print("---------------------------")

for rate in learning_rates:

    # Identical starting values
    weight = 0.0
    bias = 0.0

    losses = []

    for i in range(iterations):

        predictions = weight * x + bias

        error = predictions - y

        loss = np.mean(error ** 2)
        losses.append(loss)

        # Calculate gradients
        dw = 2 * np.mean(error * x)
        db = 2 * np.mean(error)

        # Update parameters
        weight -= rate * dw
        bias -= rate * db

    all_losses[rate] = losses

    print("\nLearning Rate:", rate)
    print("Initial Loss:", losses[0])
    print("Final Loss:", losses[-1])

# Plot loss against iteration
plt.figure(figsize=(9, 5))

for rate, losses in all_losses.items():
    plt.plot(losses, label=f"Learning Rate = {rate}")

plt.xlabel("Iteration")
plt.ylabel("Mean Squared Error Loss")
plt.title("Gradient Descent Loss Comparison")
plt.legend()
plt.grid(True)
os.makedirs("outputs", exist_ok=True)
plt.savefig("outputs/loss_plot.png")
plt.show()

print("\nLoss graph saved successfully!")
