name=str(input("Enter the name:"))
words=name.split()
result=""
for word in words:
    result+=word[0].upper()+"."
print(result[:-1])
