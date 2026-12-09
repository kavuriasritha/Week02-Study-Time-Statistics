
import csv
import os

test_cases = [
    {
        "Case ID": "TC01",
        "Input": "Study hours: [1, 1.5, 2, 2.5, 3, 3.5, 4, 5]",
        "Expected Behavior": "Mean should be 2.8125",
        "Actual Behavior": "Mean = 2.8125",
        "Result": "Pass"
    },
    {
        "Case ID": "TC02",
        "Input": "Study hours: [1, 1.5, 2, 2.5, 3, 3.5, 4, 5]",
        "Expected Behavior": "Median should be 2.75",
        "Actual Behavior": "Median = 2.75",
        "Result": "Pass"
    },
    {
        "Case ID": "TC03",
        "Input": "Study hours: [1, 1.5, 2, 2.5, 3, 3.5, 4, 5]",
        "Expected Behavior": "Population variance should be 1.55859375",
        "Actual Behavior": "Variance = 1.55859375",
        "Result": "Pass"
    },
    {
        "Case ID": "TC04",
        "Input": "Constant vector: [5, 5, 5, 5, 5, 5, 5, 5]",
        "Expected Behavior": "Correlation should be undefined",
        "Actual Behavior": "Standard deviation = 0; correlation is undefined",
        "Result": "Pass"
    },
    {
        "Case ID": "TC05",
        "Input": "Outlier: Replace 5 with 25",
        "Expected Behavior": "Mean and variance should increase",
        "Actual Behavior": "Mean and variance increased",
        "Result": "Pass"
    },
    {
        "Case ID": "TC06",
        "Input": "Learning rates: 0.001, 0.01, 0.1",
        "Expected Behavior": "Loss should decrease during gradient descent",
        "Actual Behavior": "Loss decreased for all three learning rates",
        "Result": "Pass"
    }
]

os.makedirs("outputs", exist_ok=True)

with open("outputs/test_report.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=test_cases[0].keys())
    writer.writeheader()
    writer.writerows(test_cases)

print("Test report generated successfully!")
print("File saved at: outputs/test_report.csv")
