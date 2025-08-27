"""a = int(input("Enter the number: "))


def show(n):

    if(n==0):
        return
    print(n)
    show(n-1)

show(100)"""


"""a = int(input("Enter the number: "))
decision = input("What to perform: ASC or DSC :")
if(decision == "ASC"):
    while(a<=100):
        print(a)
        a += 1
else:
    while(0< a <=100):
        print(a)
        a -= 1"""

def num(a):
    if(a > 100):
        return
    print(a)
    num(a+1)

num(0)




    



