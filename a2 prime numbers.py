lowerran=int(input("enter a lower range: "))
upperran=int(input("enter a upper range: "))
print("prime number between",lowerran,"and",upperran,"are")
for num in range(lowerran,upperran+1):
    if num>1:
        for i in range(2,num):
            if num%i==0:
              break
        else:
            print(num)
