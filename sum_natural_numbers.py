def natural_num(a):
    if(a == 0):
        return 0
    return natural_num(a-1)+a
    

sum = natural_num(5)
print(sum) 