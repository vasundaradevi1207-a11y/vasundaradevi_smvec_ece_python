a=[]
n=int(input("Enter the size:"))
for i in range(n):
    values=int(input("Enter the values:"))
    a.append(values)
print("Original List:",a)
a.append(50)
print("Add Elements:",a)
a[1]=25
print("Update Elements:",a)
a.remove(a[0])
print("Delete Elements:",a)
