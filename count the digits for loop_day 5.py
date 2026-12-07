n=int(input("Enter the number:"))
d=int(input("digits:"))
count=0
while n>0:
    digits=n%10
    if digits==d:
        count=count+1
        n//=10
        print("number of occurance:",count)
