class LibraryMember:
    def __init__(self,name,member_type,overdue_days):
        self.name=name
        self.member_type=member_type
        self.__overdue_days=overdue_days
    def get_overdue_days(self):
        return self.__overdue_days
    def calculate_fine(self):
        if self.member_type=="regular":
            return self.get_overdue_days()*5
        elif self.member_type=="premium":
            return self.get_overdue_days()*2
    def display(self):
        print("Member Name:",self.name)
        print("Fine:",self.calculate_fine())
name=input("Enter member name:")
member_type=input("Enter member type:").lower()
days=int(input("Enter overdue days:"))
member=LibraryMember(name,member_type,days)
member.display()
