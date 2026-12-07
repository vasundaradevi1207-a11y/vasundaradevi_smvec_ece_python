r=int(input("Enter the rows:"))
c=int(input("Enter the columns:"))
seats=1
for i in range(r):
    for j in range(c):
        print(seats,end=" ")
        seats+=1
print()
