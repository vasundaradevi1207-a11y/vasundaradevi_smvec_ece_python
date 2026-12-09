a=[]
n=int(input("Enter the size:"))
for i in range(n):
    values=int(input("Enter the values:"))
    a.append(values)
unique=[]
for i in a:
    if i not in unique:
        unique.append(i)
unique.sort()
if(len(unique)>=2):
    print("second largest unique number:",unique[-2])
else:
    print("not an second largest unique")
