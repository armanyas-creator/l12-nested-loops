num=int(input("enter a number: "))
t=num
numlen=0
while t>0:
    numlen=numlen+1
    t=int(t/10)
if numlen>=4:
    numlen=int(numlen/2)
    chk=0
    while num>0:
        rem=num%10
        if chk==numlen:
            mid1=rem
        elif chk==(numlen-1):
            mid2=rem
        num=int(num/10)
        chk=chk+1
    prod=mid1*mid2
    print("product of middle digits"+str(mid1)+"*"+str(mid2)+")=",prod)
else:
    print("number must be 4 or more digits")