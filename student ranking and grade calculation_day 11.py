class student:
    def __init__(self,ID,name,marks):
        self.ID=ID
        self.name=name
        self.Total=Total
    def calculate_marks(self):
        if self.average>=90:
            return "A"
        elif self.average>=80:
            return "B"
        elif self.average>=70:
            return "C"
        elif self.average>=60:
            return "D"
        else:
            return "E"
    def display(self):
        print("Student ID:",self.ID)
        print("Student Name:",self.name)
        print("Total Marks:",self.Total)
        self.average=self.Total/5
        print("Average:",self.average)
        print("Grade:",self.calculate_marks())
ID=int(input("Enter the ID:"))
Name=str(input("Enter the name:"))
Marks1=int(input("Enter the marks1:"))
Marks2=int(input("Enter the marks2:"))
Marks3=int(input("Enter the marks3:"))
Marks4=int(input("Enter the marks4:"))
Marks5=int(input("Enter the marks5:"))
Total=Marks1+Marks2+Marks3+Marks4+Marks5
s1 = student(ID,Name,Total)
s1.display()

