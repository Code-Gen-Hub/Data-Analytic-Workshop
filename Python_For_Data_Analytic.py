import pandas as pd
import matplotlib.pyplot as plt

# setting
# pd.set_option('display.max_rows', None)
# pd.set_option('display.max_columns', None)

# 1. Data Collection
url = 'https://github.com/Code-Gen-Hub/Data_Analytic_Workshop/raw/main/Employee%20Sample%20Data.xlsx'
data = pd.read_excel(url)
# print(data)

# 2. Data Cleaning
missing_value = data.isnull().sum()
# print(missing_value)

# Print only rows with NA values
# any(axis=1): Check row by row to see which row has NA value
# 1 = row by row
# 0 = column by column
print("Row by NA value:")
na_rows = data[data.isna().any(axis=1)]
print(na_rows.to_string())

data = data.dropna()
print(data.info()) # check how many rows data now

missing_value1 = data.isnull().sum()
# print(missing_value1)

# 3. Data Mining - group by Department and calculate annual salary
grouped_department = data.groupby('Department')
print(grouped_department)

department_average_salary = grouped_department['Annual Salary'].mean().reset_index()
print(department_average_salary)

# 4. Data Visualization
plt.pie(
    department_average_salary['Annual Salary'],
    labels = department_average_salary['Department'],
    autopct = '%1.2f%%'
)
plt.show()
