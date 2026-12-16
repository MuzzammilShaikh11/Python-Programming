"""
Library Management System
Add , remove , issue and return books
"""

class Book :
    def __init__(self , name , author , isbn ,price , status):
        self.name = name
        self.author = author
        self.isbn= isbn
        self.price = price
        self.status = status


class Library : 
    def __init__(self):
        self.BookShelf = dict()
    def add(self):
        name = str(input("Enter book name : "))
        author = str(input("Enter author name : "))
        isbn = int(input("Enter isbn number : "))
        price = float(input("Enter price of book : "))
        status = bool(input("Enter status of book (True/False) : "))
        book = Book(name , author , isbn , price , status)
        self.BookShelf[name] = book
    def remove(self):
        name = str(input("Enter book name to remove : "))
        if name in self.BookShelf:
            del self.BookShelf[name]
            print(f"{name} removed successfully")
        else :
            print(f"{name} not found in library")
    def issue(self):
        name = str(input("Enter book name to issue : "))
        if name in self.BookShelf:
            book = self.BookShelf[name]
            if book.status == True:
                book.status = False
                print(f"{name} issued successfully")
            else :
                print(f"{name} is not available for issue")
        else :
            print(f"{name} not found in library")
    def return_book(self):
        name = str(input("Enter book name to return : "))
        if name in self.BookShelf:
            book = self.BookShelf[name]
            if book.status == False:
                book.status = True
                print(f"{name} returned successfully")
            else :
                print(f"{name} is not issued")
        else :
            print(f"{name} not found in library")

print("MENU:","1. Add book","2. Remove book","3. Issue book","4. Return book","5. Exit",sep="\n")
while(True):
    choice = int(input("Enter choice : "))
    if(choice == 5 ):
        print("Exiting.....")
        exit()
    match choice :
        case 1 :
            lib.add()
        case 2 :
            lib.remove()
        case 3 :
            lib.issue()
        case 4 :
            lib.return_book()
        case default:
            print("Invalid choice")