word=input()
alphabets=0
digits=0
special=0
spaces=0
for ch in word:
    if(ch.isalpha()):
        alphabets+=1
    elif(ch.isdigit()):
        digits+=1
    elif ch==" ":
        spaces+=1
    else:
        special+=1
print("Alphabets:",alphabets)
print("Digits:",digits)
print("Spaces:",spaces)
print("Special:",special)
