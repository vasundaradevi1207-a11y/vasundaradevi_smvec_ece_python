a=[]
n=int(input("Enter the size:"))
for i in range(n):
    values=int(input("Enter the values:"))
    a.append(values)
print("Original values:",a)
k=2
result=a[k:]+a[:k]
print(result)

    

