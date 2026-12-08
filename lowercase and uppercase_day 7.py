n=str(input("Enter the characters:"))
result=""
for ch in n:
    if 'a'<= ch <= 'z':
        result+=chr(ord(ch)-32)
    elif 'A' <= ch <='Z':
        result+=chr(ord(ch)+32)
    else:
        result+=ch
print(result)
