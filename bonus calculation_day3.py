employee=int(input("Enter theyears:"))
salary=int(input("Enter the salary:"))
if(employee>=10):
    bonus=salary*0.20
elif(employee>=6 and employee<=10):
    bonus=salary*0.15
elif(employee>=3 and employee<=5):
    bonus=salary*0.10
elif(employee<=3):
    bonus=salary*0.05
else:
    bonus=0
print("bonus:",bonus)
print("final salary:",salary+bonus)
