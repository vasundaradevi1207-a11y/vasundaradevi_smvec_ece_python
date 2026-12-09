a=[]
a1=int(input("Enter the size:"))
b=[]
b1=int(input("Enter the size:"))
new=[]
for i in range(a1):
    values=int(input("Enter the values:"))
    a.append(values)
for j in range(b1):
    value=int(input("Enter the values:"))
    b.append(value)
for i in a:
    for j in b:
        if i==j and i not in(new):
            new.append(i)
print("Common Elements:",new)
