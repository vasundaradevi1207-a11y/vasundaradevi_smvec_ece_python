s={
    "name":["arun","kumar","ravi","bala"],
    "salary":[25000,40000,35000,20000]
    }
n=int(input("Enter the salary:"))
for i in range(len(s["name"])):
    if s["salary"][i]>n:
        print(s["name"][i])
