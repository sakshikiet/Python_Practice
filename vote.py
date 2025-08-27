name = input("Enter Your Name : ")
age = int(input("Enter Your Age : "))
gender = input("Male Or Female :")

if(gender == "Female" and 18>= age <=60):
    
    if(gender == "Female" and 21<= age <=60):
        print("Can vote and eligible for marriage")
    else:
        print("eligible for Vote but not for Marriage")
elif(gender == "Male" and 18 >= age <= 60):
    print(" Can Vote and can be eligible for marriage")
else:
    print("Cannot Vote")