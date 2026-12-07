a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a > 0 and b > 0 and c > 0:
    if a + b > c and b + c > a and a + c > b:
        print("It is a Valid Triangle")
    else:
        print("It is Not a Valid Triangle")
else:
    print("It is Not a Valid Triangle")
