a={}
n=int(input("Enter the number:"))
for i in range(n):
    email=str(input("Enter the email id:"))
    a[email]=1
count=len(a)
print("Unique id:",count)
