start=int(input())
end=int(input())
found=False
for num in range(end,start -1,-1):
    temp=num
    reverse=0
    while temp>0:
        digit=temp%10
        reverse=reverse*10+digit
        temp//=10
        if num==reverse:
            print(num)
            found=True
            break
if not found:
    print("no palindrome")
