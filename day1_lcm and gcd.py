a=int(input("enter the number:"))
if a==0:
    print("binary=0")
else:
    binary=""
while a>0:
remainder=a%2
binary=str(remainder)+binary
a//2
print("binary=",binary)
