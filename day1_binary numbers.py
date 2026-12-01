a=int(input("enter the a:"))
if a==0:
    print("binary=0")
else:
    binary=" "
while a>0:
     remainder=a%2
     Binary=str(remainder)+binary
     a//2
     print("Binary=",binary)
