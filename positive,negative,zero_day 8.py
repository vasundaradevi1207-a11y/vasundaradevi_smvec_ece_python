a=[]
n=int(input("Enter the size:"))
for i in range(n):
    values=int(input("Enter the values:"))
    a.append(values)
Z=[]
P=[]
N=[]
for i in a:
    if i==0:
        Z.append(i)
    elif i>0:
        P.append(i)
    elif i<0:
        N.append(i)
    else:
        print("Not an number")
print(Z)
print(P)
print(N)
