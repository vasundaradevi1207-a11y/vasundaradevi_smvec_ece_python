n=str(input("Enter the name:"))
words=n.split()
result=" "
for word in words:
    print(word[::-1],end=" ")
