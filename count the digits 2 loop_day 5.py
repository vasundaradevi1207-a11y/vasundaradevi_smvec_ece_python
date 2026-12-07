n=int(input("enter the number:"))
d=int(input())
count=0
for i in range(1,n+1):
    digit=n%10
    if(d==digit):
        count+=1
    n//=10
print(count)
