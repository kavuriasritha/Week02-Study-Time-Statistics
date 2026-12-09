
import numpy as np

# --------------------------------
# 1. Input Data
# --------------------------------

study_hours = np.array([
    1.0, 1.5, 2.0, 2.5,
    3.0, 3.5, 4.0, 5.0
])

quiz_marks = np.array([
    42, 48, 55, 62,
    68, 74, 81, 88
])

print("===================================")
print("     STUDY-TIME STATISTICS")
print("===================================")

print("\nStudy Hours:", study_hours)
print("Quiz Marks:", quiz_marks)

# --------------------------------
# 2. Basic Statistics
# --------------------------------

mean_value = np.mean(study_hours)
median_value = np.median(study_hours)

population_variance = np.var(study_hours)
sample_variance = np.var(study_hours, ddof=1)

population_std = np.std(study_hours)
sample_std = np.std(study_hours, ddof=1)

print("\n--- Basic Statistics ---")
print("Mean:", mean_value)
print("Median:", median_value)
print("Population Variance:", population_variance)
print("Sample Variance:", sample_variance)
print("Population Standard Deviation:", population_std)
print("Sample Standard Deviation:", sample_std)

# --------------------------------
# 3. Dot Product
# --------------------------------

dot_product = np.dot(study_hours, quiz_marks)

print("\n--- Dot Product ---")
print("Dot Product:", dot_product)

# --------------------------------
# 4. Covariance and Correlation
# --------------------------------

covariance = np.cov(study_hours, quiz_marks, ddof=1)[0, 1]
correlation = np.corrcoef(study_hours, quiz_marks)[0, 1]

print("\n--- Relationship Analysis ---")
print("Sample Covariance:", covariance)
print("Correlation:", correlation)

# --------------------------------
# 5. Outlier Experiment
# --------------------------------

outlier_hours = study_hours.copy()
outlier_hours[-1] = 25.0

print("\n--- Outlier Experiment ---")
print("Original Mean:", np.mean(study_hours))
print("Outlier Mean:", np.mean(outlier_hours))
print("Original Variance:", np.var(study_hours))
print("Outlier Variance:", np.var(outlier_hours))
print("Original Median:", np.median(study_hours))
print("Outlier Median:", np.median(outlier_hours))

# --------------------------------
# 6. Constant Vector Test
# --------------------------------

constant_vector = np.array([5, 5, 5, 5, 5, 5, 5, 5])

constant_std = np.std(constant_vector)

print("\n--- Constant Vector Test ---")
print("Constant Vector:", constant_vector)
print("Standard Deviation:", constant_std)

if constant_std == 0:
    print("Correlation is undefined because standard deviation is zero.")

# --------------------------------
# End
# --------------------------------

print("\nProgram completed successfully!")
