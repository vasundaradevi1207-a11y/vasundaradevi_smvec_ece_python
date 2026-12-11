class bonus:
    def _init_(self,name,ID,salary,rating):
        self.name=name
        self.ID=ID
        self.salary=salary
        self.rating=rating
    def calculate_salary(self):
        if self.rating==5:
            return (salary+(salary*20//100))
        elif self.rating==4:
            return (salary+(salary*15//100))
        elif self.rating==3:
            return (salary+(salary*10//100))
        elif self.rating<3:
            return ("No bonus So Salary Is:",salary)
        else:
            return invalid
    def display(self):
        print("Emp ID:",self.empID)
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("Rating:",self.rating)
        print("bonus:",self.bonus)
b=bonus(105,"shanthi",50000,5)
b.display()
        
