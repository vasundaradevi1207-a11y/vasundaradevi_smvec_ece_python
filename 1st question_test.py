income=int(input("Enter the total income:"))
expenses=[]
total=0
while True:
    item=str(input("Enter the item:"))
    if item=="done":
        break
    else:
        amount=int(input("Enter the amount:"))
        expenses.append((item,amount))
        total=total+amount
        savings=income-total
print("Income and Expense report")
print("-------------------------")
print("Total Income:",income)
print("Total expenditure,",total)
print("Net savings:",savings)
print("expense Breakdown")
for item,amount in expenses:
    print(item,":",amount)
        
