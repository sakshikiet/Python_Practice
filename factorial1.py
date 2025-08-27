# simple factorial
a = 5
fact = 1
while(a >= 1):
    fact *= a
    a -= 1
print(fact)

# factorial by recursion

def fact(a):
    if a == 0 or a == 1:
        return 1
    else:
        return a* fact(a-1)
num = 6
print(fact(num))