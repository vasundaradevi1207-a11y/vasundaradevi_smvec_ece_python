a=str(input("Enter the name:"))
found=False
for ch in a:
    if a.count(ch)==1:
        print(ch)
        found=True
        break
    if not found:
        print("No unique character")
