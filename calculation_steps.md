
# Manual Calculation Verification

## 1. Mean Calculation

Study hours:

[1, 1.5, 2, 2.5, 3, 3.5, 4, 5]

Formula:

Mean = Sum of all values / Number of values

Mean = (1 + 1.5 + 2 + 2.5 + 3 + 3.5 + 4 + 5) / 8

Mean = 22.5 / 8

Mean = 2.8125

Verified Python output: 2.8125

## 2. Population Variance Calculation

Formula:

Population Variance = Sum of squared deviations / N

Mean = 2.8125

Squared deviations:

(1 - 2.8125)^2 = 3.28515625

(1.5 - 2.8125)^2 = 1.72265625

(2 - 2.8125)^2 = 0.66015625

(2.5 - 2.8125)^2 = 0.09765625

(3 - 2.8125)^2 = 0.03515625

(3.5 - 2.8125)^2 = 0.47265625

(4 - 2.8125)^2 = 1.41015625

(5 - 2.8125)^2 = 4.78515625

Sum of squared deviations = 12.46875

Population Variance = 12.46875 / 8

Population Variance = 1.55859375

Verified Python output: 1.55859375


## 3. First Gradient Descent Step

Learning rate = 0.001

Initial weight = 0

Initial bias = 0

Normalized input and output values are used.

Initial predictions = 0

Initial loss = 1.000000

Gradient for weight:

dw = 2 * mean(error * x)

dw = -1.9899944282

Gradient for bias:

db = 2 * mean(error)

db = 0

Update weight:

new weight = old weight - learning rate * dw

new weight = 0 - (0.001 * -1.9899944282)

new weight = 0.0019899944282

Update bias:

new bias = 0 - (0.001 * 0)

new bias = 0

Loss after the first update:

Loss = 0.9960438823

These calculations use normalized data and the mean squared error formula.
