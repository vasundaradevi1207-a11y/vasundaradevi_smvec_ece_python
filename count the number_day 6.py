sentence=str(input("Enter the sentence:"))
count=0
inside=False
for ch in sentence:
    if ch!=" " and not inside:
        count=count+1
        inside=True
    elif ch==" ":
        inside=False
print(count)
