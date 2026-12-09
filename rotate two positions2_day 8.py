a=[]
n=int(input("Enter the size:"))
for i in range(n):
    values=int(input("Enter the values:"))
    a.append(values)
print("original values:",a)
for i in range(2):
    temp=a[0]
    for j in range(len(a)-1):
        a[j]=a[j+1]
    a[-1]=temp
print("Rotated values:",a)
