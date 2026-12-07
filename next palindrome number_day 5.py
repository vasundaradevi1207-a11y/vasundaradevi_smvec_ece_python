N=int(input("Enter the number:"))
N=N+1
while True:
    temp=N
    rev=0
    while temp>0:
        digit=temp%10
        rev=rev*10+digit
        temp=temp//10
        if(N==rev):
            print("next palindrome number crt:",N)
            break
        N=N+1









    
