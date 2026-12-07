n=int(input("Enter the no of students:"))
m=int(input("Enter the no of subjects:"))
for i in range(n):
    total=0
    print("student:",i+1)
    for j in range(m):
        marks=int(input("Enter the marks:"))
        total=total+marks
        average=total/m
print("Total marks:",total)
print("Average marks:",average)
