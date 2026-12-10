n=int(input("Enter the number:"))
products={}
for i in range(n):
    name,price=input("Enter product name and price:").split()
    products[name]=int(price)
product=input("Enter product name to update:")
new_price=int(input("Enter new price:"))
if product in products:
    products[product]=new_price
    print("Updated Products:",products)
else:
    print("Product not found")
