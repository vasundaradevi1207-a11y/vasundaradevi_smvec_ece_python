n=int(input("Enter the number:"))
salaries={}
for i in range(n):
    name,salary=input().split()
    salaries[name]=int(salary)
salary_total=0
for salary in salaries.values():
    salary_total+=salary
    print(name)
