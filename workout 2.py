

##Indexing

'''s='hello'
len(s)



##note
s='hello'
print([s])'''

##silicing

'''a='programming'
print(a[0:7:])
print(a[0:3:1])
print(a[0:7:5])'''

## string method
'''s='gunasekaran'
print(s.upper())
print(s.lower())'''


##swapcase
'''s='SIVAmani'
print(s.swapcase())

s='sivamani'
print(s.capitalize())'''

'''s=python Programming
print(s.Title)'''

'''s=gunasekaran
print(s.index('n'))'''

#split
'''s='guna sekaran'
print(s.split('a'))'''

'''s='sivamani'
print(s.rsplit('a'))'''

#replacement
'''s='hello'
print(s.replace('e','a'))'''


#join
'''s='gunasekaran'
g='@'.join (s)
print(g)'''

#strip
''''d='##### hello #####'
print(d.strip('#'))

#l.strip
g='##### guna #####'
print(g.lstrip('#'))


#r.strip
g='##### sekar #####'
print(g.rstrip('#'))'''

#startswith
'''s='guna'
print(s.startswith('n'))

s='guna'
print(s.endswith('u'))'''

#is upper
'''s='gunasekaran'
print(s.isupper())

s='gunasekaran'
print(s.islower())'''

#alpha
'''g='sekar'
print(g.isalpha())

g='sekar 1234'
print(g.isalpha())'''


#alnum
'''g='sekar'
print(g.isalnum())

g='sekar123'
print(g.isalnum())

g='123'
print(g.isalnum())

g='#$'
print(g.isalnum())'''

#is space
'''s='  '
print(s.isspace())

s='guna'
print(s.isspace())

s='123'
print(s.isspace())'''

#is digit
'''s='12345'
print(s.isdigit())

s='sfe123'
print(s.isdigit())'''

#count
'''r='sellamuthu'
print(s.count(l))'''


##int
'''a=10
print(str(a))'''

##Type
'''a=10
print(bool(a))'''

##boolean
'''a=10
print(float(a))'''

##string
'''a=10
print(complex(a))'''


##complex
'''a=10
print(int(a))'''

##list
'''g=978707
c="guna"
print(list(str(g)))
print(set(str(g)))
print(str(g))
print(bool(g))
print(c)'''

##tuple
'''s='978707'
print(bool(s))
print(str(s))
print(list(s))'''

##control statement
##conditional statement
'''n=int(input("Enter a number:"))
if n>0:
    print("It is a positive number ")
else:
    print("It is a negative number")'''

##divisible by 3 and 5
'''n=int(input("Enter the number:"))
if n%3==0 and n%5==0:
    print("divisible by 3 and 5")'''

'''n=input ("Enter the character:")
if n in "aeiouAEIOU":
    print("value")'''


'''n=input(("Enter the Character:"))
if n==n.upper():
        print(n.lower())
else:
    print(n.upper())'''


'''n=input(("Enter the character:"))
if n.isalnum():
    print("not special a character")

else:
    print("spcial character")'''

dict1={1:"veg",2:"non veg",3:"paneer"}
dict2={"veg":100,"non veg":200,"paneer":500}
for i in dict1:
    print(i,dict1[i])
a=int(input('Enter the choice:'))
b=dict2[dict1[a]]
print(dict1[a],b)
c=int(input('Enter the quantity:'))
total=b*c
print('Total amount:',total)
    


        















    

