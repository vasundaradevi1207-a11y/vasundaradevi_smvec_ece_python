
balance=float(input("Enter initial balance:"))
n=int(input("Enter the no of deposits:"))
m=int(input("Enter the no of withdrawals:"))
for i in range(n):
    deposit=float(input("Enter deposit amount:"))
    balance=balance+deposit
for j in range(m):
    withdrawal=float(input("Enter withdrawal amount:"))
    if withdrawal<=balance:
        balance=balance-withdrawal
    else:
        print("insufficient balance")
print("Total Balance:",balance)
