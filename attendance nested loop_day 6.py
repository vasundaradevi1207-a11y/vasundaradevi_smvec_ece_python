n=int(input("Enter the number of students:"))
attendance=0
for i in range(n):
    days=int(input("Enter the days present:"))
    for j in range(attendance):
        attendance=attendance+days
        print("Total Attendance:",attendance)
