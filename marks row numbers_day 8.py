marks=[[70,80,90],[85,75,89],[90,95,99]]
highest_total=0
row_number=0
for i in range(len(marks)):
    total=sum(marks[i])
    if total>highest_total:
        highest_total=total
        row_number=i+1
print("Row:",row_number)
print("Total:",highest_total)
