#dictionary
'''dic={0:'a',1:'b'}
print(dic[0])
print(dic[1])
print(dic[2])'''

#modification
'''dic={}
dic[2]='a'
print(dic)

dic[2]=0
print(dic)'''

#key
'''d={'a':1,'b':2,'c':3}
c=d.keys()
print(c)'''


#value
'''d={'a':1,'b':2,'c':3}
c=d.values()
print(c)'''

#Items
'''d={'a':1,'b':2,'c':3}
c=d.items()
print(c)'''

#get
'''d={'a':1,'b':2,'c':3}
c=d.get('b','c')
print(c)'''

#update
'''d={'a':1,'b':2,'c':3}
d.update({'a':4})
d.update({5:60})
print(d)'''

#pop
'''d={'a':1,'b':2,'c':3}
d.pop('a')
print(d)'''

#pop_item
'''d={'a':1,'b':2,'c':3}
d.popitem()
c=d.popitem()
print(c)'''

#clear
'''d={'a':1,'b':2,'c':3}
d.clear()
print(d)'''

#setdefault
'''print("setdefa")
d={'a':1,'b':2,'c':3}
d.setdefault('d',20)
print(d)'''

#fromkey
'''d={1,2,3}
d=dict.fromkeys(d,20)
print(d)'''

#monthly salary
'''name=['Ram','vasanth','somu','naveen']
sal=[1000,20000,25000,40000]
dic={}
for i in range(len(name)):#(0,4) i=3
    hike=sal[i]+sal[i]*15/100
    dic [name[i]]=hike
print(dic)'''
#create list
'''name=['Ram','Vasanth','Somu','Naveen']
lst=[]
for i in range (len(name)):
    if len(name[i])>=6:
        lst.append(name[i])
print(lst)'''

'''s={111,2222,33333,5555,55}
lst=list(s)
dic={}
for i in range(len(s)):
    dic[i]=len(str(lst[i]))
print(dic)'''

'''for i in range(1,11):
     print(i)
#comprenshion
print([i for i in range(1,11)])

lst=[]
for i in range(1,11):
    lst.append(i)
print(lst)'''

'''lst=[1,2,3,4,5,6,7,8,9,10]
l1=[]
for i in lst:
     l1.append(i**2)
print(l1)
#comprenshion
a=[i**2 for i in lst]
print(a)'''


'''lst=[1,2,3,4,5,6,7,8,9,10]
l1=[]
for i in lst:
     if i%2==0:
          l1.append(i)
print(l1)
#comprenshion
a=[i for i in lst if i%2==0]
print(l1)'''

#if_else_fotr:
'''lst={1,2,3,4,5,6,7,8,9,10}
l1=[]
for i in lst:
     if i%2==0:
          l1.append(i**2)
     else:
          l1.append(i**3)
print(l1)

a=[i**2 if i%2==0 else i**3 for i in lst]
print(a)'''
          
'''m=[]
for i in range(5):
     m.append([])
     for j in range(5):
          m[i].append(j)
print(m)

m=[[j for j in range (5)]for i in range(5)]
print(m)'''

#Nested if comprehension
'''lst=[-1,-2,-3,1,2,3,4,5,6]
l=[]
for i in lst:
    if i > 0:
        l.append()
print(l)

a=[i for i in lst if i>0 if i%2==0]
print(a)'''

#set comprehension
'''a=set()
for i in range(5):
    a.add (i**2)
print(a)

lst=[1,2,3,4,5]
a=set()
for i in lst:
    a.add(i**2)
print(a)'''

'''a={i**2 for i in range (5)}
print(a)


b=[1,2,3,4,5]
a={i**2 for i in b}
print(a)'''

#only for & if
'''a=set()
for i in range(10):
    if i%2==0 and i!=0:
        a.add(i)
print(a)        
    
a={i for i in range (10)if i%2==0 and i!=0}
print(a)

b=[1,2,3,4,5,6,7,8]
a=set()
for i in b:
    if i % 2==0 and i!=0:
        a.add(i)
print(a)

a={i for i in b if i%2==0 and i%0}
print(a)'''

'''b=[1,2,3,4,5,6,7,8,9,10]
a=set()
for i in b:
      if i>5 and i<10:
          a.add(i)
print(a)        
          
a={i for i in b if i>5 and i<10}
print(a)'''

'''b=['apple','Apple','orange','ORANGE']
a=set()
for i in b:
      if i[0]in 'aeiou':
            a.add(i)
print(a)'''


'''a=set()
for i in range(1,5):
      for j in range(1,5):
            a.add(i*j)
print(a)'''

#only for and itelse
'''a=set()
for i in range(1,5):
      if i%2==0:
            a.add('even')
      else:
            a.add('add')
print(a)'''            

#Dictionary comprehension
'''a=[1,2,3,4,5]
e={a[i]:i for i in range(len(a))}
print(e)'''

a=[1,2,3,4,5,1]
'''dic={}
for i in range(len(a)):
      dic[a[i]]=i
print(dic)'''

'''b={a[i]:i for i in range(len(a))}
print(b)'''

'''a=[1,2,3,4,5,6]
dic={}
for i in range(len(a)):
    if a[i]%2==0:
       dic[a[i]]=a[i]**2
print(dic)       

b={a[i]:a[i]**2 for i in range(len(a)) if a[i]%2==0}
print(b)'''

'''a=[1,2,3,4,5]
dic={}
for i in range(len(a)):
      if i>2==0:
     print(dic)

a=[('a',1),('b',2),('c',3),('d',4)]
dic={}
for i,j in a:
      if j>2:
            dic[i]=j
print(dic)
print()
#comprehension
e={i:j for i,j in a if j>2}
print(e)
#range
print()
for i in range(len(a)):
      if a[i][1]>2:
            dic[a[i][0]]=a[i][1]
print(dic)'''

'''print("com")
a=[('a',1),('b',2),('c',3),('d',4)]
dic={}
e={a[i][0]:a[i][1] for i in range(len(a)) if a[i][1]>2}
print(e)'''

'''a=['apple','APPLE','orange','ORANGE']
b={}
for i in range(len(a)):
    if a[i][0] in 'aeiou':
        b[a[i]]=len(a[i])
    else:
        b[a[i]]=i
print(b)'''        
#comprehension
'''e={a[i]:len(a[i]) if a[i][0] in "aeiou" else i for i in range (len(a))}'''

#Nested if
'''a=[('a',10),('b',20),('c',11),('d',8)]
dic={}
for i,j in a:
    if j>10:
         if j%2==0:
             dic[i]=j
print(dic)             
            
#comprehension
e={i:j for i,j in a if j>10 if j%2==0}
print(e)'''

##
'''b={'a':10,'b':20,'c':12',d':8}
dic={}
for i,j in b.items():
    if j>10:
        if j%2==0:
            dic[i]=j
print(dic)'''

'''{2:{2:4,3:6},3:{2:6,3:9}}
out={}
for i in range(1,4):
    inn={}
    if i!=1:
        for j in range(1,4):
            if j!=1:
               inn[j]=i*j
               out[i]=inn
print(out)'''

'''g=[90,95,75,80,55,44]
{i>95,'Excellent'if i>=90 else'good' if i>=70 else 'average' if i>=50 else 'poor' for i in a}'''

'''a=[90,95]
print(type(a))

a=90
print(id(a))

a=75
print(dir(a))

a=95
print(help(9))


print(divmod(6,5))'''

'''b=[90,95,40,60,65,80]
for i in range(len(b)):
    print(f"{b[i]}-->{i}")'''
#enumerate
'''for i,j in enumerate(b):
     print(f"{j}->{i}")'''

'''l=[90,95,40,60,65,80]
for i,j in enumerate(l):
    if i%2==0 and i!=0:
        print(j)
for i in range (len(l)):
    if i%2==0 and i!=0:
        print(l[i])'''

'''g=['facebok','apple','grapes','orange']
u=[]
a=[]'''
'''for i in range(len(g)):
    if g[i][-1].lower() in 'aeoiu':
        u.append(g[i])
print(u)        
print()'''    
'''for i,j in enumerate(g):
    if j [-1].lower()in'aeiou':
        a.append(j)
print(a)'''

#comprehension
'''a=[j for i,j in enumerate(g)if j[-1].lower() in "aeiou"]
print(a)'''

#Range comprehension
'''a=[g[i]for i in range (len(g)) if g[i][-1].lower()in "aeiou"]
print(a)'''
            
#enumerate
'''r=['facebook','apple','grapes','orange']
dic={}
for i,j in enumerate(r):
    if len (j)%2==0:
        dic[len(j)]=i
    else:
        dic[j]=i
print(dic)'''

#range
'''l=['facebook','apple','grapes','orange']
l1={}
for i in range (len(l)):
    if len (l[i])%2==0:
        l1[len(l[i])]=i
    else:
        l1[l[i]]=i
print(l1)'''

'''s='hello'
print(s)
a=5
b=5
print(a+b)

s=int(input("number"))
print(s%10)
print(s//10)'''




    
    
    


    
























