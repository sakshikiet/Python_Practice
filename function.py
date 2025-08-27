def cal(a,b):
    operation = input("Enter the operation to be performed: +, -, *, /, % : ")
    if(operation == "+"):
        print(a+b)
    elif(operation == "-"):
        print(a-b)
    elif(operation == "*"):
        print(a*b)
    elif(operation == "/"):
        if(b==0):
            print("cannot divide by zero")
        else:
            print(a/b)
    elif(operation == "%"):
        print(a%b)
    
a = float(input("Enter the number1: "))
b = float(input("Enter the number2:  "))
(cal(a,b))

    