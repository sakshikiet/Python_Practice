i = 1
while(i<=100):
    if (i%3 == 0 and i%5 == 0):
        print("Fizz_bizz")
    elif(i%3==0):
        print("Fizz")
    elif(i%5 == 0):
        print("bizz")
    else:
        print(i)
    i +=1