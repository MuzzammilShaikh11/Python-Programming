"""
Contact Book Using Dictionary
Add , search , update ,delete contacts
"""

contacts_directory = dict()

def addContact(name):
    ph = int(input("Enter mobile no : "))
    email = str(input("Enter email address : "))
    address = str(input("Enter address : "))
    contact = {'name' : name , 'ph':ph , 'email' : email , 'address' : address}
    return contact

def search(name):
    if name in contacts_directory :
        print(contacts_directory[name])
        return True
    else :
        return False

def update(name):
    if not search(name):
        print("Does not exist")
        return 
    else :
       contacts_directory.update(addContact(name))

def delete(name):
    if search(name):
         del contacts_directory[name]
    else :
        print("The name you wish to dlete does not exist")

print("----------Contact Book System----------")
print("MENU", "1. Add contact" , "2. Search contact", "3. Update contact" , "4. Delete contact", "5. Exit", sep="\n" , end="\n")

while(True) :
    choice = int(input("Enter choice : "))
    if(choice == 5) :
        print("Exiting.....")
        exit(0)
    match(choice):
        case 1 :
            name = str(input("Enter name : "))
            contacts_directory[name] = addContact(name)
        case 2 :
            name = str(input("Enter contact name : "))
            if search(name):
                print("Searched successfully")
            else :
                print(name +" does not exist")
        case 3 :
            name = str(input("Enter contact name : "))
            update(name)
        case 4 :
            name = str(input("Enter contact name : "))
            delete(name)
        case default : 
            print("Invalid choice")






