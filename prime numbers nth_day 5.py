n=int(input("Enter the positive number:"))
count=0
num=2
while count<n:
    for i in range(2,num):
        if num%i==0:
            break
    else:
        count+=1
    if count==n:
        print("The",n,"the prime number is:",num)
        break
    num+=1

