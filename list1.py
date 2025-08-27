"""a = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
i = 0
while(i<=len(a)-1):
    print(a[i])
    i += 1"""


"""a = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
value = int(input("Enter the number : "))
i = 0
while(i<=len(a)-1):
    if(a[i] == value):
        print(i)
        break
    else:
        i += 1  """


"""a = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
for val in a:
    print(f"index for {val} is {a.index(val)}")"""

a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
for val in a:
    if(val%2 == 0):
        print(val)
    
