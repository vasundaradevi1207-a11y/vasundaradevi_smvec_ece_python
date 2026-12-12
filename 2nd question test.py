a,b,c=map(int,input("Enter the three number:").split())
total=a+b+c
if (total%3!=0):
    print(-1)
else:
    avg=total//3
    operations=(abs(a-avg)+abs(b-avg)+abs(c-avg))//2
print(operations)
            
