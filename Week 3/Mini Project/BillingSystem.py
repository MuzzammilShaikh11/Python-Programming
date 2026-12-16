"""
Billing System (OOP-Bassed)
Product class  - attributes : name , price ,quantity
Bill class - total calculation + tax
Display final bill in tabular format
"""

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

class Bill:
    def __init__(self):
        self.products = []
        self.total = 0
        self.tax_rate = 0.05  # 5% tax

    def add_product(self, product):
        self.products.append(product)
        self.total += product.price * product.quantity

    def calculate_tax(self):
        return self.total * self.tax_rate

    def display_bill(self):
        print("Final Bill:")
        print("{:<20} {:<10} {:<10} {:<10}".format("Product Name", "Price", "Quantity", "Total"))
        for product in self.products:
            total_price = product.price * product.quantity
            print("{:<20} {:<10} {:<10} {:<10}".format(product.name, product.price, product.quantity, total_price))
        tax = self.calculate_tax()
        grand_total = self.total + tax
        print("\nSubtotal: {:.2f}".format(self.total))
        print("Tax (5%): {:.2f}".format(tax))
        print("Grand Total: {:.2f}".format(grand_total))

print("MENU:", "1. Add Product", "2. Display Bill", "3. Exit", sep="\n")
bill = Bill()
while True:
    choice = int(input("Enter choice: "))
    if choice == 3:
        print("Exiting.....")
        exit()
    match choice:
        case 1:
            name = str(input("Enter product name: "))
            price = float(input("Enter product price: "))
            quantity = int(input("Enter product quantity: "))
            product = Product(name, price, quantity)
            bill.add_product(product)
            print(f"Product {name} added successfully.")
        case 2:
            bill.display_bill()
        case default:
            print("Invalid choice")