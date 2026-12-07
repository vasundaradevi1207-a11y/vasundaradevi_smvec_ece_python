
n=int(input("Enter the no of food of items:"))
i=1
total=0
while i<=n:
    items=str(input("Enter the items:"))
    price=float(input("Enter the price:"))
    quantity=int(input("Enter the quantities:"))
    amount=price*quantity
    total=total+amount
    i=i+1
print("Total Bill:",total)
