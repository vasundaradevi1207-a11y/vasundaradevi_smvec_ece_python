a={}
n=str(input("Enter the sentence:"))
b=n.split()
for word in b:
    if word in a:
        a[word]+=1
    else:
        a[word]=1
for word,count in a.items():
    print(word+":",count)
    
