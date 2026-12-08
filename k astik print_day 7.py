n=int(input("Enter the number:"))
for i in range(7):
    for j in range(4):
        if((j==0)or(i==0) and (j==1)or(i==1) and (j==1)or(i==2) and (j==1)or(i==2) and (j==1)or(i==1) and (j==2)or(i==0) and (j==3)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
        
