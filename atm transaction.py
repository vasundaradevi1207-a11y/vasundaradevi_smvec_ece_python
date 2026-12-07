balance=10000
amount=int(input("Enter the withdraw amount"))
if amount%500==0 and amount<=balance and amount>0:
           print("withdrawal posiible")
           print("remaining balance")
else:
           print("not withdrawal balance")
