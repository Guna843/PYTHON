## '''n=input("enter the character")
##if n in "aeiouAEIOU":
##     print("value")"""
##
##n=input("Enter a character")
##if ord(n)>=ord('A') and ord(n)<=order('Z'):
##     print(chr(ord(n)+32))'''
##
##
##'''n=int(input("Value need"))
##no=n
##s=0
##while n>0:
##     a=n%10
##     fact=1
##     i=1
##     while i<=a:
##          fact=fact*i
##          i+=1
##     s=s+fact
##     n=n//10                                                                                                                 
##if no==s:
##     print("strong number")
##else:
##     print("not strong")'''
##
##
##'''n=int(input())
##i=2
##if n>2:
##    while i<n:
##        if n%i==0:
##            print("It is not prime number")
##            break
##
##        i+=1
##    else:
##        print("It is not prime number")
##    else:
##        print("It is not a prime number ")'''
##
##'''for i in range(0,10,2 ):
##    print("hello world")'''
##'''n=int(input("enter number"))
##for i in range(1):
##    if n%2==0:
##        print(even)
##    else:
##        print(not even)'''
##
##'''m=0
##for i in range(1,21):
##    m=i
##    if m%2==0:
##        print(m)'''
##"""s=input()
##for i in range(len(s)):
##    print(s[i])"""
##'''s='hello'
##for i in s:
##    print(i)'''
##
##'''i=1
##while i<10:
##    print(i)
##    i=i+1
##else:
##    print("hello")'''
##
##'''password="12345678"
##i=0
##a=3
##while i<a:
##           n=input("enter")
##           if n==password:
##               print("login")
##               break
##            else:
##                print("Invalid")
##                i+=1
##            else:
##                print("Invalid password")'''
##
i=1
while i<=10:
    print(f"enter the student{i}")
    sub1=int(input("enter the mark1:"))
    sub2=int(input("enter the mark2:"))
    sub3=int(input("enter the mark3"))
    sub4=int(input("enter the mark4"))
    sub5=int(input("enter the mark5"))
    mark=sub1+sub2+sub3+sub4+sub5
    tot=float((mark/500)*100)
    print(tot)
    if tot>=90:
        print("A grade")
    elif tot>=80:
       print("B grade")
    elif tot>=70:
         print("C grade")
    elif tot>=60:
          print("D grade")
    elif tot>=50:
        print("E grade")
    elif tot>=40:
        print("F grade")
    elif tot>=30:
        print("G grade")
    elif tot>=20:
        print("H grade")
    elif tot>=10:
        print("i grade")
    

             
             
             

         
    










