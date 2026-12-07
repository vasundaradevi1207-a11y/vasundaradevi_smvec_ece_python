a=int(input("Enter the units:"))
if(a>=500):
    print("excessive consumption")
elif(a>=301 and a<=500):
    print("high consumption")
elif(a>=100 and a<=300):
    print("normal consumption")
elif(a<=100):
    print("low consumption")
else:
    print("no consumption")
