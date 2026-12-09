n=int(input("Enter the number:"))
for i in range(7):
    for j in range(5):
        if((j==0)or(i+j==4 and i<=3)or(i-j==2 and i>=4)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
