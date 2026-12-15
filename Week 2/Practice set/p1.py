"""
Create a list and perform CRUD operations
"""

list_l = []

def create(item) :
    global list_l
    list_l.append(item)

def read():
    for item in list_l:
        print(item, end=" ")
    print()

def update(idx , item):
    global list_l
    if(idx>0 and idx<len(list_l)):
        list_l[idx] = item
    else :
        print("Invalid index")

def delete(item):
    global list_l
    if item in list_l :
        list_l.remove(item)
    else :
        print("Item did not exist in list : invalid operation")


while(True):
    choice = str(input("Enter choice : "))
    if choice == "e" :
        print("Exiting.....")
        exit(0)
    match choice :
        case "c" :
            item = input("Enter item : ")
            create(item)
        case "r" :
            read()
        case "u" :
            item = input("Enter item : ")
            idx = int(input("Enter index : "))
            update(idx , item)
        case "d":
            item = input("Enter item : ")
            delete(item)
        case default :
            print("Invalid choice")
            

