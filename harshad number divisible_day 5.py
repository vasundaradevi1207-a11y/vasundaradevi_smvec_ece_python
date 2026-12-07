a=int(input("Enter the number:"))
original=a
total=0
while a>0:
    digit=a%10
    total+=digit
    a//=10
if original>0 and original%total==0:
    print("Harshad Number")
else:
    print("Not Harshad Number")
    
