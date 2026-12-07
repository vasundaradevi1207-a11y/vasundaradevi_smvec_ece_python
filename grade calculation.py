a=int(input("Enter the first subject:"))
b=int(input("Enter the second subject:"))
c=int(input("Enter the third subject:"))
d=int(input("enter the fourth subject:"))
e=int(input("enter the fifith subject:"))
f=a+b+c+d+e
print(f)
g=f/2
print(g)
if(g>=90):
    print("grade A")
elif(g>=80):
    print("grade B")
elif(g>=70):
    print("grade C")
elif(g>=60):
    print("grade D")
elif(g>=50):
    print("grade E")
else:
    print("not pass")
