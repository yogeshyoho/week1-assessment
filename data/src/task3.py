import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
os.makedirs("data", exist_ok=True)
os.makedirs("reports", exist_ok=True)
marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [90, 88, 95],
    [55, 60, 70]
])
print("\nNUMPY ANALYSIS")
print("Marks:\n", marks)
print("Shape:", marks.shape)
print("Student averages:", marks.mean(axis=1))
print("Subject averages:", marks.mean(axis=0))
grace_marks = marks + 5
print("After grace marks:\n", grace_marks)
weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(marks, weights)
print("Weighted scores:", weighted_scores)
employees = pd.DataFrame({
    "emp_id": [1001, 1002, 1003, 1004, 1005, 1006,
               1007, 1008, 1009, 1001],
    "name": ["Arun", "Priya", "Rahul", "Divya", "Karthik",
             "Meena", "Suresh", "Anitha", "Vijay", "Arun"],
    "department": ["Sales", "HR", "IT", "IT", "Finance",
                   "Sales", "IT", "HR", "Finance", "Sales"],
    "city": ["Chennai", "Chennai", "Bangalore", "Chennai",
             "Mumbai", "Bangalore", "Chennai", "Mumbai",
             "Chennai", "Chennai"],
    "salary": [30000, 45000, 60000, None, 90000,
               52000, 68000, None, 55000, 30000],
    "experience": [2, 3, 5, 6, 8, 4, 7, 2, 5, 2]
})
employees.to_csv("data/employees_analysis.csv", index=False)
df = pd.read_csv("data/employees_analysis.csv")
print("\nPANDAS ANALYSIS")
print(df.info())
print(df.describe())
print("\nLOC:")
print(df.loc[0:3, ["name", "department", "salary"]])
print("\nILOC:")
print(df.iloc[0:3, 0:4])
print("\nSalary above 50000:")
print(df[df["salary"] > 50000])
print("\nMissing values:")
print(df.isnull().sum())
median_salary = df["salary"].median()
df["salary"] = df["salary"].fillna(median_salary)
df = df.drop_duplicates()
df["salary"] = df["salary"].astype(int)
df["experience"] = df["experience"].astype(int)
print("\nCleaned employee data:")
print(df)
departments = pd.DataFrame({
    "department": ["Sales", "HR", "IT", "Finance", "Marketing"],
    "head": ["Ramesh", "Lakshmi", "Suresh", "Kumar", "Priya"],
    "budget": [500000, 400000, 900000, 700000, 300000]
})
departments.to_csv("data/departments.csv", index=False)
summary = df.groupby("department").agg(
    headcount=("emp_id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)
print("\nDepartment Summary:")
print(summary)
inner_merge = pd.merge(
    df, departments, on="department", how="inner"
)
left_merge = pd.merge(
    departments, df, on="department", how="left"
)
outer_merge = pd.merge(
    departments, df, on="department", how="outer"
)
print("\nINNER JOIN:")
print(inner_merge)
print("\nLEFT JOIN:")
print(left_merge)
print("\nOUTER JOIN:")
print(outer_merge)
no_employees = outer_merge[
    outer_merge["emp_id"].isna()
]["department"].unique()
print("\nDepartments without employees:")
print(no_employees)
department_salary = df.groupby("department")["salary"].mean()
plt.figure(figsize=(8, 5))
department_salary.plot(kind="bar", label="Average Salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()
plt.savefig("reports/bar_chart.png")
plt.close()
print("Insight: IT has a higher average salary than Sales.")
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, label="Salary Distribution")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("reports/histogram.png")
plt.close()
print("Insight: The histogram shows the distribution of employee salaries.")
plt.figure(figsize=(8, 5))
plt.scatter(df["experience"], df["salary"], label="Employees")
plt.title("Experience vs Salary")
plt.xlabel("Experience")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("reports/scatter_chart.png")
plt.close()

print("Insight: Salary generally increases with experience in this sample.")
salary_by_experience = df.groupby("experience")["salary"].mean()
plt.figure(figsize=(8, 5))
plt.plot(
    salary_by_experience.index,
    salary_by_experience.values,
    marker="o",
    label="Average Salary"
)
plt.title("Average Salary by Experience")
plt.xlabel("Experience")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()
plt.savefig("reports/line_chart.png")
plt.close()
print("Insight: The line chart shows how average salary varies with experience.")
print("\nAll 4 charts generated successfully!")
