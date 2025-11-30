# importing necessary libraries
import pandas as pd
import numpy as np

# loading the Dataset
df= pd.read_csv("sample_employee_dataset.xlsx")
print(df.head())

# checking the missing values
print('Missing values in each column')
print(df.isnull() .sum())

df['Salary (INR)'].fillna(['Salary (INR)'].mean(), inplace = True)

df['Performance Rating'].fillna(df['Performance Rating'].median(), inplace=True)

df.replace([np.inf, -np.inf], np.nan, inplace=True)

df.fillna(df.mean(), inplace=True)


# remove duplicate records
df.drop_duplicates(inplace=True)

# replace negative salary
df['Salary (INR)'] = np.where(df['Salary (INR)'] < 0, df['Salary (INR)'].mean(), df['Salary'])

salary_mean = df['Salary (INR)'].mean()
salary_std = df['Salary (INR)'].std()
lower_bond = salary_mean - (3* salary_std)
upper_bond = salary_mean + (3* salary_std)

# remove rows where salary is too high or two low 
df = df[(df['Salary (INR)'] >= lower_bond)]

