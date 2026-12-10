a=[]
b=[]
c=[]
n=int(input("Enter the size of first line:"))
m=int(input("Enter the size of second line:"))
for i in range(n):
    value=int(input("Enter the value:"))
    a.append(value)
for i in range(m):
    value=int(input("Enter the value:"))
    b.append(value)
for i in range(n):
    c.append(a[i])
    c.append(b[i])
print("First List:",a)
print("Second List:",b)
print("Merge List:",c)
