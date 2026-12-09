a=[]
n=int(input("Enter the size:"))
for i in range(n):
    value=int(input("Enter the value:"))
    a.append(value)
result=[]
for i in a:
    if i not in result:
        result.append(i)
print("original list:",a)
print("list of after duplicates:",result)
