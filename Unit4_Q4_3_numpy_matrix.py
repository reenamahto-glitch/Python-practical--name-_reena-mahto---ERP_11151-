# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 4 | Question: 4.3
import numpy as np

np.random.seed(1)
data = np.random.randint(100, 500, 120)        # 1D array of 120 values
matrix = data.reshape(30, 4)                   # 30 days x 4 stores
weekly = data.reshape(3, 10, 4)                # (3, 10, 4) view
print("Shapes:", matrix.shape, weekly.shape)

print("\nColumn sum :", matrix.sum(axis=0))
print("Column mean:", matrix.mean(axis=0))
print("Column std :", matrix.std(axis=0).round(2))
print("Row sum (first 5 days):", matrix.sum(axis=1)[:5])
print("Best day per store (argmax):", matrix.argmax(axis=0))

print("\nFirst 7 days, store 1:", matrix[:7, 0])
print("Block 1 of weekly view, first 2 days:\n", weekly[0, :2])

# boolean indexing: above 90th percentile
p90 = np.percentile(matrix, 90)
print("\n90th percentile:", p90)
print("Outliers:", matrix[matrix > p90])

# broadcasting: percentage share per day and 18% tax
share = matrix / matrix.sum(axis=1).reshape(30, 1) * 100
print("\nShare % (first 2 days):\n", share[:2].round(2))
print("With 18% tax (first 2 days):\n", (matrix * 1.18)[:2].round(2))

# replace invalid values (negative) with median
bad = matrix.astype(float)
bad[0, 0] = -1
bad[5, 2] = -1
median = np.median(bad[bad > 0])
bad[bad < 0] = median
print("\nInvalid values replaced with median:", median)
print("Row 0:", bad[0], "Row 5:", bad[5])
