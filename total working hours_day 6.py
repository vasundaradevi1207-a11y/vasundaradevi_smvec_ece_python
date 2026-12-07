n=int(input("Enter the no of employees:"))
total=0
count=0
for i in range(1,n+1):
    hours=int(input("Enter the total hours working:"))
    for j in range(1,6):
        total=total+hours
        count=count+1
        print("total working hours:",total)
