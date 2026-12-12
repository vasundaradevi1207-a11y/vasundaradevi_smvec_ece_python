class product:
    def __init__(self,ID,name,price,stock,quantity):
        self.ID=ID
        self.name=name
        self.price=price
        self.stock=stock
        self.quantity=quantity
    def calculate_purchase(self):
        return self.price*self.quantity
    def display(self):
        print("Product ID:",self.ID)
        print("Product Name:",self.name)
        print("Price:",self.price)
        print("Purchased quantity:",self.quantity)
        print("Total Amount:",self.calculate_purchase())
        print("Remaining Stock:",self.stock-self.quantity)
s1 = product(103,"My Laptop HP",50000,15,5)
s1.display()
