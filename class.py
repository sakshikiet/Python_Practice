"""class Student:
    college_name = "KIET Group of Institution"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def welcome(self):
        print("welcome student")



s1 = Student("sakshi", 94)
print(s1.name)
print(s1.marks)
print(Student.college_name)

s2 = Student("vanshika", 94)
print(s2.name)
print(s2.marks)
print(Student.college_name)

s1.welcome()"""

"""class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    
    def avg(self, marks):
        sum = 0
        for i in marks:
            
            sum += i
        return(sum/len(marks))
        

s1 = Student("sakshi", [98, 98, 97])

print(s1.avg(s1.marks))"""

class Calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
    
    def add(self):
        sum = self.num1 + self.num2
        return sum
    
    def sub(self):
        sub = self.num1 - self.num2
        return sub
    

    def mul(self):
        mul = self.num1 * self.num2
        return mul

    def div(self):
        div = self.num1 / self.num2
        return div
    
s1 = Calculator(12, 4)
print(s1.add())
print(s1.sub())
print(s1.mul())
print(s1.div())