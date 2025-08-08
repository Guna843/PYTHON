 #oops
'''class Demo:
    a=10
    b=20
    c=10
d=Demo()
print(d.a)
print(d.b)
print(d.c)
d1=Demo()
d1.a=100
print(d1.a)'''


'''class Demo:
    a=10
    b=200
    c=10
d=Demo()
print(d.a)
print(d.b)
print(d.c)
d1=Demo()
d1.a=100
d1.b=20
d1.c=10
print(d1.a)
print(d1.b)
print(d1.c)
d2=Demo()
d2.a=200
d2.b=400
d2.c=70
print(d2.a)
print(d2.b)
print(d2.c)'''

'''class Demo:
    def add(self,a,b):
        print(self)
        print(a)
        print(b)
obj=Demo()
obj.add(4,3)'''
'''print(obj)'''

#self
'''class Bank:
    b_Name ='SBI'
    IFSC_code='SBI@123'
    loc='coimbator'
    def __init__(self,name,phone):
        self.name=name
        self.phone=phone
obj1=Bank('sasi',6788595594)
obj2=Bank ('Raj',875349768)
print(obj1.name)
print(obj2.name)
print(obj1.phone)
print(Bank.loc)'''
#Inheritance
'''class Demo:
    a=10
    b=20
class sample (Demo):
    obj=sample()
    print(obj.a)'''

#single level Inheritance
'''class add:
    a=20
    b=10
class sub(add):
    pass
obj=sub()
print(obj.a)
print(obj.b)'''


'''class college:
    b_Name='KSR college of Engineering'
    Branch_course='Dept_MCA'
    loc='Erode'
    def __init__(self,name,phone):
        self.name=name
        self.phone=phone
obj1=college('Gunasekaran',7864523679)
print(obj1.name)
print(college.b_Name)
print(college.loc)
print(college.Branch_course)
print(obj1.phone)'''


'''class Sum:
    def add(self,a,b):
        print(a+b)
    def sub(self,a,b):
        print(a-b)
class one(Sum):
    def multi(self,a,b):
        print(a*b)
obj=one()
obj.add(4,5)
obj.sub(15,10)
obj.multi(15,5)

s={'a':'A','B':'B','c':'C','D':'D','e':'E'}
class upper:
    def check():
       sl1={}
       for i,j in s.items():
           if i.islower():
               sl1[i.upper()]=j
           else:
               sl1[i]=j
       print(sl1)
upper.check()'''

#Multilevel
'''class Grandfather:
    def gold(self):
        print('gold')
class father (Grandfather):
    def propertie(self):
        print('properties')
class son(father):
    def House (self):
        print("house")
obj=son()
obj.gold()
obj.propertie()
obj.House()'''

#Multiple
'''class Father:
    def land(self):
        print('land')
class Mother:
    def gold(self):
        print('gold')
class son(Father,Mother):
    pass
obj=son()
obj.land()
obj.gold()'''

#Hierarchical
'''class Father:
    def land(self):
        print('land')
class son1(Father):
    def gold(self):
        print('gold')
class son2(Father):
    def car(self):
        print('car')
obj=son1()
obj.land()
obj.gold()
os=son2()
os.car()'''


#Hybrid
'''class Animal:
    def sound(self):
        print('sound')
class Lion(Animal):
    def running(self):
        print('running')
class Tiger(Animal):
    def running(self):
        print('running')
class liger(Lion,Tiger):
    def height(self):
        print('height')
obj=liger()
obj.sound()
obj.running()
obj.running()'''

#MRO
'''class Demo:
    def dis (self):
        print('This is Demo')
class sample:
    def dis(self):
        print('This is Dmo')
class sample1(sample,Demo):
    pass
##    def dis(self):
##        print('sample')
oj=sample1()
oj.dis()'''

'''class Father:
    def land(self):
        print('land')
class Mother:
    def gold (self):
        print('gold')
class son(Father,Mother):
    pass
obj=son()
obj.land()
obj.gold()'''


'''class libin:
    def next(self):
        print('next')
class guna:
    def order(self):
        print('order')
class friend(libin,guna):
    print('best friend')
obj=friend()
obj.next()
obj.order()'''

#public
'''class Demo:
    _a=10
##    print(a)
obj=Demo()
print(obj._a)'''

'''class a:
    s=10
    _b=20
    __c=30
class d(a):
    pass
obj=d()
print(obj.s)
print(obj._b)
print(obj.__c)'''

#Atm
'''class a:
    def __init__(self,name,atmpin):
        self.name=name
        self.__atmpin=atmpin
        
    def get_pin(self):
        pin=int(input("Enter pin"))
        if pin==123:
            print(self.__atmpin)
    def set_pin(self,old_pin,new_pin):
        if old_pin==self.__atmpin:
            self.__atmpin=new_pin
class b(a):
    pass
obj=b('Raj',123)
print(obj.name)
obj.get_pin()
print(obj.set_pin(123,324))
obj.get_pin()'''

##Getter
##class sample:
##    def __init__(self,name,age):
##        self.name=name
##        self.__age=age
##    def get_age(self):
##        print(self__age)
##    def set_age(self,age):
##        self.__age=age
##        print(self.__age)
##    def def_age(self):
##        def self__age
##    a=property(get_age,set_age,del_age)
##    obj=sample('Raja',25)
##    obj.a
##    obj.a=13


'''class Student:
    def __init__(self,name,roll_no,mark):
        self.__name=name
        self.__roll_no=roll_no
        self.__mark=mark
    def get_name(self):
        print(self.__name)
    def get_roll_no(self):
        print(self.__roll_no)
    def get_mark(self):
        print(self.__mark)
    def set_mark(self,mark):
        if mark>=90: 
            self.__mark=mark
            print(self.__mark)
            print("A grade")
        elif mark>=75:
            self.__mark=mark
            print(self.__mark)
            print("B grade")
        elif mark>=35:
            self.__mark=mark
            print(self.__mark)
            print("c grade")
        elif mark<35:
            self.__mark=mark
            print(self.__mark)
            print("poor")
            
        else:
            print("invalid mark")
    def display_report(self):
        print(f"Name:{self.__name}")
        print(f"Roll_no:{self.__roll_no}")
        print(f"Marks:{self.__mark}")
std1=Student("Guna",101,95)
std1.get_name()
std1.set_mark(75)
std1.display_report()'''

#Abstraction
'''from abc import ABC,abstractmethod
class sample:
    @abstractmethod
    def chat(self):
        pass
    @abstractmethod
    def stories(self):
        pass
    def post(self):
        print('post')
class insta (sample):
    def chat(self):
        print('chat')
    def stories(self):
        print('stories')

i=insta()
i.chat()
i.stories()'''


'''class Bike:
    def sound(self):
        print('sound')
class KTM(Bike):
    def sound(self):
        print('KTM')
class TVS(KTM):
    def sound(self):
        print('TVS')
K=KTM
T=TVS
U=int(input("Enter 1or2:"))
if U==1:
    k.sound()
elif U==2:
    T.sound()'''

'''class Demo:
    def demo(self):
        print('demo')
class sample:
    def sample(self):
        print('sample')
o=sample()
d=Demo()
d.demo()
o.sample()'''


#create an abstract class shape with an abstract method area

'''from abc import ABC, abstractmethod
class shape (ABC):
    @abstractmethod
    def area(self):
        pass
class circle(shape):
    def area (self):
        r=int(input("Enter the radius:"))
        return 2.14*r*r
class Rectangle(shape):
    def area (self):
        l=int(input("Enter the length:"))
        w=int(input("Enter the width:"))
        return l*w
f=Rectangle()
f1=circle()
print(f.area())
print(f1.area())'''

#create an abstract class Animal
'''from abc import ABC,abstractmethod
class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass
class Dog(Animal):
    def speak (self):
        return'bark'
class Cat (Animal):
    def speak(self):
        return 'meya'
obj=Dog()
obj1=Cat()
print(obj.speak())
print(obj1.speak())'''

#Method shadowing
'''class Demo:
    def chat(self):
        print('hello')
class sample(Demo):
    def chat(self):
        super().chat()
        print('Hi')
obj=sample()
obj.chat()'''

#method overriding
'''class Whatsapp_v1:
    def chat (self):
        print('loc','payment','photo')
class Whatsapp_v2(Whatsapp_v1):
    def chat(self):
        super().chat()
        print('audio')
obj=Whatsapp_v2()
obj.chat()'''

#method overloading
'''from multipledispatch import dispatch
class Demo:
    @dispatch(int,int)
    def demo(a,b):
        return a+b
    @dispatch(float,float)
    def demo(a,b):
        return a+b
    @dispatch(str,int)
    def demo(a,b):
        c=str(b)
        return(a+C)
m=Demo()
print(m.demo(2,3))'''


#class method
'''class Demo:
    a=0
    @classmethod
    def class_method(cls):
        cls.a+=1
        return cls. a
obj=Demo()
print(obj.class_method())'''


##class Demo:
##    def __init__(self,name,sal):
##        self.name=name
##        self.sal=sal
##    @classmethod
##    def_class_name(cls,a):
##        name,sal=a.split(' ')
##        return cls.(name,int(sal))
##
##obj=Demo.classname('Raj_2000')
##print(obj.classname())

#static method
'''class Demo:
    def __init__(self,name,loc):
        self.name=name
        self.loc=loc
    @classmethod
    def class_name(cls,loc):
        cls.loc=loc
        return cls.loc
    @staticmethod
    def class_msg(msg):
        print(msg)
obj=Demo('Raj','coimbatore')
obj.class_msg('hello')
print(obj.class_name("Dharapuram"))'''

'''import os
print(os.getcwd())
print(os.chdir("C:\Users\laptop\Desktop\python"))       
print(os.getcwd())  
print(os.mkdir('gunasekaran'))'''


###Without context Manager
##'''import os
##os.chdir(r"C:\Users\laptop\Desktop\python")
##a=open("siva.py","r")
##print(a.read())'''
####d.close()

##With Context Manager        
##'''import os
##os.chdir(r"C:\Users\laptop\Desktop\python")
##with open('siva.py','r')as guna:
##    print(guna.read())
##    print(guna.readline())
##    print(guna.readlines())'''


