"""
Employ Data Analysis
Dataset : Employ Dataset (Kaggle)
Load CSV using Pandas
Calculate average slary , department count
Filter employees against slary threshhold
Export result to a new csv
"""

from pathlib import Path
import csv
import pandas as pd

#Load data
file_path = Path(__file__).parent/"employee_salary_dataset.csv"
df = pd.read_csv(file_path)
print("This is the data loaded : ")
print(df)

salary_avg = df["Monthly_Salary"].mean()
print(f"Average salary  = {salary_avg}")

department_count = df["Department"].value_counts()
print(f"Department count =\n {department_count}")

try:
    global threshold
    threshold = float(input("Enter salary threshold : "))
except:
    print("Entered invalid value.")

print(df[df["Monthly_Salary"]>threshold])

result = pd.DataFrame({
    "Average salary ":[salary_avg],
    "Department count ":[department_count],
})
result.to_csv("Employee_analysis.csv", index = False)
df[df["Monthly_Salary"]>threshold].to_csv("Employee_analysis.csv" , mode="a" , index=False , header=True)

