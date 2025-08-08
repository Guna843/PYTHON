#classandobject
class Student:
    
    def _init_(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def display(self):
        print(f"Name:{self.name}")
        print(f"age:{self.age}")
        print(f"Marks:{self.marks}")
s=Student('deepak',28,45)
s1=Student('praveen',34,67)
s.display()
s1.display()

#Encap
class Person:
    def _init_(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(f"Name:{self.name}")
        print(f"Age:{self.name}")
class Employee(Person):
    def _init_(self,name,age,empid):
        super()._init_(name,age)
        self.empid=empid
    def display2(self):
        super().display()
        print(f"EMPID:{self.empid}")
c=Person("deepak",30)
c=Employee('deepak',23,"E123")
c.display2()'''

