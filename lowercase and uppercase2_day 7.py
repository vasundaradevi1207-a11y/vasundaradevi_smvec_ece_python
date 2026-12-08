n=str(input("Enter the character:"))
for i in n:
    if i.islower():
        print(i.upper(),end="")
    elif i.isupper():
        print(i.lower(),end="")
    else:
        print("It is not an alphabet",end="")

