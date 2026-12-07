n=int(input("Enter the no of products:"))
m=int(input("Enter the no of days:"))
for i in range(1,n+1):
    sales=0
    print("Product:",i)
    for j in range(1,m+1):
        quantity=int(input("Enter the quantity:"))
        sales=sales+quantity
print("Total sales:",sales)
