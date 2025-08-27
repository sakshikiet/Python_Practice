def count(a):
    if(a == 100):
        return
    print(a)
    count(a+1)

i = int(input("enter the number: "))
count(i)