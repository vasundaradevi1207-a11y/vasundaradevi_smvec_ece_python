a=[]
n=int(input("Enter the size:"))
for i in range(n):
    values=int(input("Enter the values:"))
    a.append(values)
print("Original List:",a)
print("\nUsing For Loop:")
for i in a:
    print(i,end=",")
print("\nUsing While Loop:")
i=0
while i<len(a):
    print(a[i],end=",")
    i=i+1
