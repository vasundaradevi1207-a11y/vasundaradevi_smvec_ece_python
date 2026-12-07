word="programming"
char='g'
first=word.find(char)
last=word.rfind(char)
if char==-1:
    print("character not found")
else:
    print("character first position:",first)
    print("character last position:",last)
