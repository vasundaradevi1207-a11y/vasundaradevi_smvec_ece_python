a=int(input("Enter the temperature:"))
if(a<=18):
    print("turn on heating")
elif(a>=18 and a<=25):
    print("comfortable temperature")
elif(a>=25 and a<=35):
    print("turn on cooling")
elif(a>35):
    print("critical temperature alert")
else:
    print("no the temperature:")
