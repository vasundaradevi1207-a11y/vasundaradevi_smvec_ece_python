a=int(input("Enter the name:"))
found=False
for ch in a:
    if word.count(ch)==1:
        print(ch)
        found=True
        break
    if not found:
        print("No unique character")
