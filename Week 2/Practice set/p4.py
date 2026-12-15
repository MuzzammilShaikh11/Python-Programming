"""
Find largest and smallest number in a list
"""

nums= list()

for i in range(10) :
    try :
        nums.append(int(input("Enter a number : ")))
    except:
        print("Enter a valid number ")

print("Maximum number is "+str(max(nums)))
print("Minimum number is "+str(min(nums)))