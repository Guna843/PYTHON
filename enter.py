####"""n=int(input("Enter a nunber"))
####if n%3==0 and n%5==0:
####    print("divisible by 3and5")"""
####
####"""n =int(input("Enter a number"))
####if n%2==0:
####       print(n**3)
####else:
####      print(n**2)"""
####
####"""n=input(("Enter a character"))
####if  n==n.upper():
####    print(n.lower())
####else:
####    print(n.upper())"""
####
####"""n=input(("Enter a character"))
####if n.is upper():
####    print(n.lower())
####
####else:
####    print(n.upper())"""
####
####"""print(ord('A'))
####print(ord('a'))
####print(ord('B'))
####print(ord('b'))
####print(ord("s"))"""
####
####"""print(chr(97))
####print(chr(1))
####print(chr(5))
####print(chr(55))
####print(chr(65))"""
####
####"""n=input(("Enter a character"))
####
####if n.isalnum():
####    print("not special character")
####else:
####    print("special character")"""
####
####"""age=int(input("enter a charater"))
####if age>=18 :
####    print("eligible for vote")
####else:
####    print("not eligible for vote" )"""
##
####if n[-1] in "aeiou":
####    print(n[::-1])
####else:
####    print(n)
####
##
####n=int(input("enter the number"))
####if n %2==0:
####     print(n.imag)
####else:
####     print(n.real)
##
####n=int(input("enter the number"))
####if n>0:
####      print("happy")
####else:
####      print("sad")
####
##
####n=int(input("enter a number"))
####if(n%4==0 or n%400==0) and n%100!= 0:
####     print("It is a leap year")
####else:           
####     print("It is not leap year")
##
####n=int(input("enter a number"))
####if n>0:
####     print("positive")
####elif n<0:
####     print("negative")
####elif n==0:
####     print("netural")
##
####n=int(input("enter a number"))
####if n%3==0 and n%5==0:
####     print(" fizzbezz")
####elif n%5==0:
####     print("fizz")
####elif n%3==0:
####     print("buzz")
####else:
####     print("not divisible by 3 and 5")
##
####mark=int(input("enter a mark"))
####if mark>90:
####     print("A grade")
####elif mark>80:
####     print("B grade")
####elif mark>70:
####     print("C grade")
####elif mark>60:
####     print("D grade")
##
####y=int(input("enter the year"))
####if (y%4==0):
####     print ("leap year")
####elif(y%400==0):
####      print("leap year")
####elif(y%100!=0):
####     print("not leap year")
##
###leap year in nested
##
##"""g=int(input("enter the year"))
##if(g%4==0 or g%400):
##     if(g%4==0 and g%400):
##          print("leap year")
##     else:
##          print("not leap year")
##else:
##     print("not leap year")"""
##
###nested
##
##"""n=int(input("enter year"))
##if n%4==0:
##     if n%100==0:
##          if n%400==0:
##               print("leap year")
##          else:
##               print("not")
##      
##     else:
##          print("leap")
##          
##else:
##     print("a not leap")"""
##
### highest number
##"""a=int(input("enter a number"))
##b=int(input("enter B number"))
##c=int(input("enter C number"))
##
##if(a>b and a>c):
##     if(b>c):
##          print(b)
##     else:
##          print(c)
##if(b>a and b>c):
##     if(a>c):
##          print(a)
##     else:
##          print(c)
##if(c>a and c>b):
##     if(a>b):
##          print(a)
##     else:
##          print(b)"""
##
###2nd highest number
##'''a=int(input("enter a number"))
##b=int(input("enter B number"))
##c=int(input("enter C number"))
##
##if(a>b and a>c):
##     if(b>c):
##          print(b)
##     else:
##          print(c)
##if(b>a and b>c):
##     if(a>c):
##          print(a)
##     else:
##          print(c)
##if(c>a and c>b):
##     if(a>b):
##          print(a)
##     else:
##          print(b)
##if(a==c):
##    print(a)
##else:
##    print(c)'''

##n=int(input("Enter a number:"))
##if n>0:
##    if n%2==0:
##        print("it is even")
##        print("It is positive number")
##    else:
##        print("it is odd")
##        print("It is positive number")
##if(n<0):
##    if n%2==0:
##        print("It is negative number")
##        print("it is even")
##    else:
##        print("It is negative number")
##        print("it is odd")

#oddOReven

##a=int(input("a number")) 
##b=int(input("a number"))
##c=int(input("a number"))
##
##if a>b and a>=b:
##    h=a
##elif b>=a and b>=c:
##    h=b
##else:
##    h=c
##
##    s=None
##
##if a!=h:
##        s=a
##ifb!=h:
##    if s is none or b>s:
##        s=b
##if c!=h:
##    if s is none or c>s:
##        s=c


##i=0
##while i<=5:
##     i=i+1
##     print(i)


##i=6
##while i>1:
##    i=i-1
##    print(i)


##i=1 
##while i<=10:
##    i=i+1
##    if(i%2==0):
##        print(i)

##i=0
##while i<10:
##    i=i+1
##    if(i%2!=1):
##        print(i)

##i=1
##while i<=10:
##    
##    if(i%3==0):
##        print(i)
##    i=i+1

r=0
n=int(input())
while n>0:
    a=n%10
    r=r*10+a
    n=n//10
print(r)

#palindrome

n=int(input("Enter the number:"))





     















