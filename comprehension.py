
'''a=[1,2,3,4]
b=[2,3,4]
c=list(zip(a,b))
print(c)'''

'''a=[1,2,3,4,5]
b=[2,3,4,5,6]
c=[]
for i in range(len(b)):
    d=a[i]*b[i]
    c.append(d)
print(c)'''
   
'''for i,j in zip(a,b):
    f=i*j
    c.append(f)
print(c)'''

'''l1=[1,2,3,4,5]
l2=[2,3,4]
l3=[]
for i in range (len(l2)):
    c=l1[i]*l2[i]
    l3.append(c)
print(l3)'''

'''for i ,j in zip(l1,l2):
    c=i*j
    l3.append(c)
print(l3)'''
#add
'''l1=[1,2,3,4,5]
l2=[2,3,4,5,6]
l3=[3,4,5,6,7]
l4=[]
for i in range(len(l1)):
    m=l1[i]+l2[i]+l3[i]
    l4.append(m)
print(l4)'''
#function
'''def add(a,b):
    print(a+b)
add(4,5)
add(5,5)'''

#return
'''def add (a,b):
    return a+b
print(add(4,5))'''

'''def add(a):
    if a%2==0:
        return"hello"
    else:
        return"bye"
print(add(int(input('Enter a number'))))'''



'''def isprime(a):
    if a<=1:
        return "not prime"
    prime='prime'
    for i in range(2,a):
        if a%i ==0:
            prime='not prime'
        return prime
print(isprime(6))'''

#fact

'''odef fact(b):
    if b==0:
        return 0
    f=1
    for i in range(1,b+1):
        f=f*i
    return f
print(fact(int)(input)("enter b value:"))'''
#palindrome
'''def pal (a):
    c=""
    s=a
    for i in s:
        if i.isalnum():
            c+=i
    return c==c[::-1]
print(pal("madam"))'''

#fibanacci
'''def fib(a):
    c,b=0,1
    for i in range(a):
        print(c,end='')
        c,b=b,c+b
print(fib(5))'''

#range

'''def vowels(a):
    count=0
    for i in a:
        if i in 'aeiouAEIOU':
            count=count+1
    return count
print(vowels(input("Enter a value:")))'''

#collection
'''def vowels(a):
    count=0
    for i in a:
        if i in "aeiouAEIOU":
           count=count+1
    return count
print(vowels(input("Enter 1 value:")))'''

'''def reverse_list(a):
    r=[]
    for i in range(len(a)-1,-1,-1):
        r.append(a[i])
    return r
print(reverse_list([5,6,7,8]))'''

'''def reverse_list(a):
    left=0
    right=len(a)-1
    while left < right:
        t=a[left]
        a[left]=a[right]
        a[right]=t
        left=+1
        right=-1
    return a    
print(reverse_list([1,2,3,4]))'''

'''def digit(a):
    sum =0
    a=abs(a)
    while a>0:
        digit=a%10
        sum+=digit
        a//=10
    return sum
print(digit(-1234))'''

#duplicate method
'''def dup(a):
    s=[]
    duplicate=[]
    for i in a:
        if i in s and i not in duplicate:
            duplicate .append(i)
        else:
            s.append(i)
    return duplicate
print(dup([1,2,3,2,1,4]))'''

#bankprogram deposite
'''user_amount={"ram":1000,"somu":2000}
user_upid={"ram":1234,"somu":123456}
user_name=input("enter a user _name")
def bank(user_name):
    pin=int(input("enter_id"))
    if pin==user_upid[user_name]:
        amount=int(input("enter the amount:"))
        user_amount[user_name]+=amount
        return user_amount[user_name]
print(bank(user_name))'''

#check bank balance
'''user_amount={"ram":1000,"somu":2000}
user_upid={"ram":1234,"somu":123456}
user_name=input("enter a user _name")
def bank(user_name):
    pin=int(input("enter_id"))
    if pin==user_upid[user_name]:
        amount=int(input("enter the amount:"))
        user_amount[user_name]+=amount
        return user_amount[user_name]
print(bank(user_name))'''

'''user_amount={"ram":1000,"somu":2000}
user_upid={"ram":1234,"somu":123456}
user=int(input("Choice:"))
if user==1:'''
#lambda    
'''a=int(input("Enter a number"))
def sq (a):'''

#map
'''lst=[1,2,3,4,5]
print(list(map(lambda i:i**2,lst)))'''

'''lst=[1,2,3,4,5]
def a(b):
    return b**2
print(list(map(a,lst)))'''


'''lst=['    apple    ','  is  ','  for  ' ]
print(list(map(lambda i:i.lstrip(),lst)))'''

'''l1=['a','b','c','d']
l2=[1,2,3,4]
print(dict(map(lambda l1,l2:(l1,l2),l1,l2)))'''

#filter
'''l1=[1,2,3,4,5,6,7,8]
print(list(filter(lambda g:g%2==0,l1 )))'''
'''l1=[1,2,3,4,5,6,7,8]
def a(b):
    return b%2==0
print(list(filter(a,l1)))'''

l1=['for','is','even','odd']
print(list(filter(lambda n:len(n)%2==0,l1)))

    
    


        



    
