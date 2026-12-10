n=int(input())
marks={}
for i in range(n):
    subject,mark=input().split()
    marks[subject]=int(mark)
total=0
for mark in marks.values():
    total+=mark
average=total/n
print("Total Marks:",total)
print("Average Marks:",average)
