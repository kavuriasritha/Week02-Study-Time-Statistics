# Week 02 - Mathematics and Statistics for Machine Learning

## 1. Project Overview

This project demonstrates the application of mathematics and statistics in Machine Learning using Python.

It covers statistical calculations, vector and matrix operations, probability, covariance, correlation, outlier analysis, derivatives, and gradient descent.

## 2. Objectives

- Calculate mean, median, variance, and standard deviation.
- Perform vector dot product and matrix multiplication.
- Calculate covariance and correlation.
- Understand joint and conditional probability.
- Understand the effect of outliers.
- Explore derivatives and finite differences.
- Understand gradient descent and learning rates.

## 3. Dataset

The main project uses eight fictional study-hour values and their corresponding quiz marks.

**Study Hours:**  
[1, 1.5, 2, 2.5, 3, 3.5, 4, 5]

**Quiz Marks:**  
[42, 48, 55, 62, 68, 74, 81, 88]

Data provenance: Self-created synthetic sample data for educational purposes.

The Sheet 3 exercises also use separate sample datasets provided in the practical material.

## 4. Technologies Used

- Python
- NumPy
- Matplotlib
- CSV

## 5. Environment Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install numpy matplotlib
```

## 6. Execution Order

Run the programs from the project root directory.

### Main Week 02 implementation

```bash
python study_statistics.py
python gradient_descent.py
python test_report.py
```

### Sheet 3 practical programs

```bash
python walkthrough.py
python statistics_workshop.py
python learn_one_weight.py
python guided_practice.py
```

## 7. Project Files

- `study_statistics.py` - Statistical calculations and outlier experiment.
- `gradient_descent.py` - Gradient descent comparison and loss plot.
- `walkthrough.py` - Basic NumPy and gradient descent walkthrough.
- `statistics_workshop.py` - Statistical calculations and outlier experiment.
- `learn_one_weight.py` - One-weight gradient descent implementation.
- `guided_practice.py` - Guided exercises 2.1 to 2.8.
- `test_report.py` - Generates the test report.
- `calculation_steps.md` - Manual calculation verification.
- `outputs/loss_plot.png` - Gradient descent loss graph.
- `outputs/test_report.csv` - Test report.
- `screenshots/` - Practical execution screenshots.

## 8. Results

- Mean study time: 2.8125 hours.
- Median study time: 2.75 hours.
- Population variance: 1.55859375.
- Sample variance: 1.78125.
- Correlation: Approximately 0.995.
- The outlier increased the mean and variance.
- Correlation is undefined for a constant vector.
- Learning rate 0.1 produced the lowest final loss among the three tested rates after 100 iterations.
- Sheet 3 exercises 2.1 to 2.8