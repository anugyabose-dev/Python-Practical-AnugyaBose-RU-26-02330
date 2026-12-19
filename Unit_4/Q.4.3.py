# Name: Anugya Bose
# ERP: RU-26-02330
# Unit: 4
# Question: 4.3

import numpy as np

np.random.seed(1)    # same random values every run

# ---------- array creation and reshaping ----------
data = np.random.randint(20, 100, 120)     # 1D array of 120 values
matrix = data.reshape(30, 4)               # 30 days x 4 stores
weekly = matrix.reshape(3, 10, 4)          # 3 periods x 10 days x 4 stores

print("1D shape:", data.shape)
print("Matrix shape:", matrix.shape)
print("Weekly view shape:", weekly.shape)
print("First 5 days:\n", matrix[:5])

# ---------- row-wise and column-wise statistics ----------
print("\nRow-wise (per day):")
print("Sum of first 5 days:", matrix.sum(axis=1)[:5])
print("Mean of first 5 days:", matrix.mean(axis=1)[:5])

print("\nColumn-wise (per store):")
print("Sum :", matrix.sum(axis=0))
print("Mean:", matrix.mean(axis=0))
print("Std :", np.round(matrix.std(axis=0), 2))
print("Best day (argmax) for each store:", matrix.argmax(axis=0) + 1)

# ---------- slicing ----------
print("\nStore 3 data for first 10 days:", weekly[0, :, 2])
print("Second period, all stores, day 1:", weekly[1, 0, :])
print("Days 5 to 9, stores 1 and 2:\n", matrix[4:9, 0:2])

# ---------- boolean indexing ----------
p90 = np.percentile(matrix, 90)
outliers = matrix[matrix > p90]
print("\n90th percentile:", p90)
print("Outliers above 90th percentile:", outliers)
print("Number of outliers:", outliers.size)

# ---------- broadcasting ----------
total_per_day = matrix.sum(axis=1).reshape(30, 1)
share = matrix / total_per_day * 100                # percentage share of each store
print("\nPercentage share of first 3 days:\n", np.round(share[:3], 2))

with_tax = matrix * 1.18                            # add 18% tax to every value
print("Values with 18% tax (first 3 days):\n", np.round(with_tax[:3], 2))

normalized = matrix - matrix.mean(axis=0)           # subtract each store's mean
print("Normalized (first 3 days):\n", np.round(normalized[:3], 2))

# ---------- replace invalid values with median ----------
faulty = matrix.copy()
faulty[2, 1] = -1          # invalid readings
faulty[10, 3] = -1
faulty[20, 0] = -1
print("\nInvalid values found:", faulty[faulty < 0].size)

valid_median = np.median(faulty[faulty > 0])        # median of valid values only
faulty[faulty < 0] = valid_median
print("Median of valid values:", valid_median)
print("After replacing:", faulty[2, 1], faulty[10, 3], faulty[20, 0])