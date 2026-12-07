a=int(input("Enter the maths marks:"))
b=int(input("Enter the physics marks:"))
c=int(input("Enter the chemistry marks:"))
total_marks=a+b+c
print(total_marks)
if(a>=60 and b>=50 and c>=50 and total_marks>=100):
    print("eligible")
else:
    print("not eligible")
