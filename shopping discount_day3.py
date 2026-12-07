value=int(input("Enter the amount:"))
if(value>=2000):
    discount=value*0.05
elif(value>=5000):
    discount=value*0.10
elif(value>=10000):
    discount=value*0.20
else:
    discount=0
print("discount:",discount)
print("final value:",value-discount)

    
