class Employee:
    def __init__(self,name,attendance):
        self.name=name
        self.__attendance_days=attendance
    def get_attendance(self):
        return self.__attendance_days
    def update_attendance(self,days):
        if days>=0 and days<=31:
            self.__attendance_days=days
            print("Attendance Updated")
        else:
            print("Invalid Attendance")
    def display(self):
        print("Employee:",self.name)
        print("Attendance:",self.get_attendance())
name=input()
attendance=int(input())
new_days=int(input())
emp=Employee(name,attendance)
emp.display()
emp.update_attendance(new_days)
emp.display()
