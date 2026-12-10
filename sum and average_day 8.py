a=[]
n=int(input("Enter the size:"))
for i in range(n):
    values=int(input("Enter the values:"))
    a.append(values)
print("Original Numbers:",a)
update=0
for i in a:
    update=update+i
    average=update/n
print("Sum Of Elements:",update)
print("Average Of Elements:",average)
