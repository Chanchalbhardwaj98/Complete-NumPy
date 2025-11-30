# Import necessary libraries
import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv(r"C:\Users\Chanchal Bhardwaj\OneDrive\Desktop\numpy\10_EmployeeDataset\sample_employee_dataset.csv")

# -----------------------------
# 1️⃣ Check for missing values
# -----------------------------
print("Missing values in each column:\n", df.isnull().sum(), "\n")

# Fill missing numerical values (like Age, Salary) with their mean
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Salary'].fillna(df['Salary'].mean(), inplace=True)

# Fill missing categorical values (like Department, City) with their mode
df['Department'].fillna(df['Department'].mode()[0], inplace=True)
df['City'].fillna(df['City'].mode()[0], inplace=True)

# -----------------------------
# 2️⃣ Replace infinite values (if any)
# -----------------------------
df.replace([np.inf, -np.inf], np.nan, inplace=True)
df.fillna(df.select_dtypes(include=np.number).mean(), inplace=True)

# -----------------------------
# 3️⃣ Remove duplicate records
# -----------------------------
print("Duplicate records before removal:", df.duplicated().sum())
df.drop_duplicates(inplace=True)
print("Duplicate records after removal:", df.duplicated().sum(), "\n")

# -----------------------------
# 4️⃣ Replace negative salary values with mean salary
# -----------------------------
df['Salary'] = np.where(df['Salary'] < 0, df['Salary'].mean(), df['Salary'])

# -----------------------------
# 5️⃣ Remove outliers (too high or too low salaries)
# Using ±3 standard deviation rule
# -----------------------------
salary_mean = df['Salary'].mean()
salary_std = df['Salary'].std()
lower_bound = salary_mean - (3 * salary_std)
upper_bound = salary_mean + (3 * salary_std)

df = df[(df['Salary'] >= lower_bound) & (df['Salary'] <= upper_bound)]

# -----------------------------
# 6️⃣ Final Summary
# -----------------------------
print("✅ Cleaned dataset preview:")
print(df.head(), "\n")

print("Dataset Shape after cleaning:", df.shape)
print("Salary Range after cleaning: {:.0f} - {:.0f}".format(df['Salary'].min(), df['Salary'].max()))

# Optional: Save cleaned data
df.to_csv(r"C:\Users\Chanchal Bhardwaj\OneDrive\Desktop\numpy\10_EmployeeDataset\cleaned_employee_dataset.csv", index=False)
print("\n✅ Cleaned dataset saved successfully!")
