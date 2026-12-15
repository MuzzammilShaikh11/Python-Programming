"""
Student Management System
Store studetn data(name , marks , roll number) in a CSV file
Add/Search/Delete functions
Save changes permanently to file
"""

import csv
import os

file_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "Students.csv"
)

def add(name, roll_number, marks):
    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, roll_number, marks])

def search(name):
    with open(file_path, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == name:
                print(f"Name: {row[0]}, Roll Number: {row[1]}, Marks: {row[2]}")
                return True
    return False

def delete(name):
    rows = []
    found = False
    with open(file_path, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] != name:
                rows.append(row)
            else:
                found = True

    if found:
        with open(file_path, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)
        print(f"Deleted record for {name}.")
    else:
        print(f"No record found for {name}.")

print("----------Student Management System----------")
print("MENU", "1. Add student" , "2. Search student", "3. Delete student" , "4. Exit", sep="\n" , end="\n")
while(True) :
    choice = int(input("Enter choice : "))
    if(choice == 4) :
        print("Exiting.....")
        exit(0)
    match(choice):
        case 1 :
            name = str(input("Enter name : "))
            roll_number = str(input("Enter roll number : "))
            marks = float(input("Enter marks : "))
            add(name, roll_number, marks)
        case 2 :
            name = str(input("Enter student name : "))
            if search(name):
                print("Searched successfully")
            else :
                print(name +" does not exist")
        case 3 :
            name = str(input("Enter student name : "))
            delete(name)
        case default : 
            print("Invalid choice")
