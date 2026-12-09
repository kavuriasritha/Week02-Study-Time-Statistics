
import numpy as np

x = np.array([2, 5, 1])
w = np.array([3, 0.5, -2])
b = 4

result = np.dot(x, w) + b

print("Weighted Score:", result)

# Change the third feature from 1 to 3
x[2] = 3

new_result = np.dot(x, w) + b

print("New Weighted Score:", new_result)

# Guided Practice 2.2: Matrix Multiplication

A = np.array([[1, 2], [0, 3]])
B = np.array([[4, 1], [2, 5]])

AB = np.dot(A, B)
BA = np.dot(B, A)

print("\nMatrix AB:")
print(AB)

print("\nMatrix BA:")
print(BA)

# Guided Practice 2.3: Conditional Probability

total_requests = 80
mobile_requests = 20
mobile_failed = 8

joint_probability = mobile_failed / total_requests

conditional_probability = mobile_failed / mobile_requests

print("\nJoint Probability:", joint_probability)
print("Conditional Probability:", conditional_probability)

# Change: 12 more mobile requests succeed
new_mobile_requests = mobile_requests + 12

new_conditional_probability = mobile_failed / new_mobile_requests

print("New Conditional Probability:", new_conditional_probability)

# Exercise 2.4
times = np.array([100, 110, 120, 130, 140])
print("\nMean response time:", times.mean())

times = np.append(times, 300)
print("Mean after peak-hour value:", times.mean())

# Exercise 2.5
values = np.array([3, 3, 9, 9])

print("\nMean:", values.mean())
print("Population variance:", values.var())
print("Sample variance:", values.var(ddof=1))
print("Population SD:", values.std())

values = values + 10
print("Mean after adding 10:", values.mean())
print("Variance after adding 10:", values.var())

# Exercise 2.6
x = np.array([-2, -1, 0, 1, 2])
y = np.array([4, 1, 0, 1, 4])

print("\nNonlinear correlation:", np.corrcoef(x, y)[0, 1])

y = 3 * x
print("Linear correlation:", np.corrcoef(x, y)[0, 1])

# Exercise 2.7
def f(w):
    return w**3

approx = (f(2.01) - f(2)) / 0.01
exact = 3 * (2**2)

print("\nApproximate derivative:", approx)
print("Exact derivative:", exact)

approx2 = (f(2.1) - f(2)) / 0.1
print("Derivative with increment 0.1:", approx2)

# Exercise 2.8
w = 8
rate = 0.25

print("\nLoss tracking:")

for step in range(3):
    w = w - rate * 2 * w
    print("Weight:", w, "Loss:", w**2)

w = 8
rate = 1.0

print("\nWith learning rate 1.0:")

for step in range(3):
    w = w - rate * 2 * w
    print("Weight:", w, "Loss:", w**2)
