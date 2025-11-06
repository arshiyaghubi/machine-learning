letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
text="Hello start the attack"
text=text.upper()


message=""
for i in text:
    if i in letters:
        message=message+i


key="GOOD"
n=int(len(message)/len(key))
m=(len(message)%len(key))
newkey=n*key+key[:m]
print(message,len(message))
print(newkey,len(newkey))
def f(ch,k):
    c=letters.find(ch)
    r=letters.find(k)
    num=c+r
    if num>=len(letters):
        num=num-len(letters)
        return letters[num]
j=0
code=""
for ch in message:
    k=newkey[j]
    code += f(ch,k)
    j=j+1
print(code)