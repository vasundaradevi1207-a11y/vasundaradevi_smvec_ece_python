n=int(input("Total no of employees:"))
count=0
for i in range(n):
    print("emp",i)
    for j in range(5):
        b=int(input("enter the working hours:"))
        count+=b
    print("total:",count)
