"""a = 5
b = 1
while(a >= 1 ):
    b = a*b
    
    a -= 1
print(b)"""

"""def factorial(fact):
    b = 1
    while(fact >= 1):
        b = fact*b
        fact -=1
    return b

fact1 = int(input("Enter the number: "))
print(factorial(fact1))"""

list = []
length = int(input("Enter the length of the list : "))
i = 0

while(i<= (length-1)):
    value = int(input("Enter the value is :"))
    list.append(value)
    i +=1
print(list)

for el in list:
    fact = 1
    if (el<0):
        print("does not exists")
    elif(el == 0):
        print("The factorial of 0 is 1")
    else:
        for i in range(1, el+1):
            fact *= i
        print("the factorial is :", fact)



    