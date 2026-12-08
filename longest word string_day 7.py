n=str(input("Enter the name:"))
word=n.split()
longest=word[0]
for words in word:
    if(len(words)>len(longest)):
        longest=words
print("longest word:",longest)

