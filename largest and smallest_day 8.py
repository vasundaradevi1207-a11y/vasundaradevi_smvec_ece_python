a=[]
n=int(input("Enter the size:"))
for i in range(n):
    values=int(input("Enter the values:"))
    a.append(values)
print("Original List:",a)
largest=a[0]
smallest=a[0]
for i in a:
    if i>largest:
        largest=i
    if i<smallest:
        smallest=i
print("Largest Numbers:",largest)
print("Smallest Numbers:",smallest)
