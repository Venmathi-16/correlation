import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Generate random variables
np.random.seed(42)

data = {
    'Maths': np.random.randint(30, 101, 50),
    'Physics': np.random.randint(30, 101, 50),
    'Chemistry': np.random.randint(30, 101, 50),
    'Computer': np.random.randint(30, 101, 50),
    'English': np.random.randint(30, 101, 50)
}

# Create DataFrame
df = pd.DataFrame(data)

# Save data as CSV
df.to_csv("student_marks.csv", index=False)

# Read CSV using delimiter and skiprows
df = pd.read_csv("student_marks.csv", delimiter=",", skiprows=0)

# Compute correlation
data_array = df.to_numpy()
correlation_matrix = np.corrcoef(data_array, rowvar=False)

# Create correlation DataFrame
correlation_matrix = pd.DataFrame(
    correlation_matrix,
    index=df.columns,
    columns=df.columns
)

print("\nCorrelation Matrix:")
print(correlation_matrix)

# Plot heatmap
plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap='coolwarm',
    fmt='.2f',
    linewidths=0.5,
    cbar=True
)

plt.title('Correlation Matrix of Student Marks')
plt.xlabel('Subjects')
plt.ylabel('Subjects')
plt.tight_layout()
plt.show()