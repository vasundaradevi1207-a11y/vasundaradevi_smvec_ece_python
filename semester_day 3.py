attendance=int(input("Enter the attendance"))
hallticket=str(input("do you have hall ticket"))
idcard=str(input("enter the id card"))
if(attendance>=70):
    print("attendance is alright")
    if(hallticket=="yes" and idcard=="yes"):
        print("permitted")
    if(hallticket=="yes" and idcard=="no"):
        print("give id card")
    if(hallticket=="no" and idcard=="yes"):
        print("give hall ticket")
else:
    print("not available item to take and come")
