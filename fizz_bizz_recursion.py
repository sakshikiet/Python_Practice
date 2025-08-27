# fizz_bizz program using recursion..

def fizz(a):
    if(a > 100):
        return 
    elif( a % 3 == 0 and a % 5 == 0 ):
        print("fizz_bizz")
    elif(a % 3 == 0):
        print("fizz")
    elif(a % 5 == 0):
        print("bizz")
    else:
        print(a)
    fizz(a+1)
    
fizz(0)