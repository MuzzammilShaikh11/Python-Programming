"""
Student Grade Calculator
Take marks as input , calculate average and assign grades
"""

no_subjects = int(input("Enter the number of subjects : "))
marks = 0
for i in range(0 , no_subjects):
    x = int(input(f"Enter marks for subject {i+1} : "))
    marks = marks + x
average = marks/no_subjects
grade = "A"
if average > 90 :
    grade = "A+"
elif average > 80 :
    grade = "A"
elif average > 70 :
    grade = "B+"
elif average > 60 :
    grade = "B"
elif average > 50 :
    grade = "C"
elif average > 40 : 
    grade = "D"
else :
    grade = "E"
print(f"Average is {average}\nGrade assigned is {grade}")
