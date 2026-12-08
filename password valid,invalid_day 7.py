n=input("Enter the password:")
uppercase=0
lowercase=0
digit=0
special_character=0
for ch in n:
    if(ch.isupper()):
        uppercase=1
    elif(ch.islower()):
        lowercase=1
    elif(ch.isdigit()):
        digit=1
    else:
        special_character=1
if(1<=len(n)<=100 and uppercase and lowercase and digit and special_character):
    print("Valid Password")
else:
    print("Invalid Password")
