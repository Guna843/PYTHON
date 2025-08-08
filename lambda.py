#lambda
'''a=int(input("Enter a number"))
def sq(a):
    return a**2
print(sq(a))'''

'''a=int(input("Enter a number"))
b=lambda a:a**2
print(b(a))'''


'''a=float(input("Enter a number"))
def sq (a):
    return len (str(a).split('.')[1])
print(sq(a))'''


'''a=float(input("Enter a number:"))
b=lambda a:len(str(a).split('.')[1])
print(b(a))'''

'''a=int (input("Enter a number:"))
def sq(a):
    return len(str(a))
print(sq(a))'''

'''a=int (input("Enter a number:"))
b=lambda a:len(str(a))
print(b(a))'''

'''a=input ("Enter the number:")
def ups(a):
    return a.upper()
print(ups(a))'''

'''a=input ("Enter the number:")
b=lambda a:a.upper ()
print(b(a))'''

b={}
def dic(a):
    for i in range(len(a)):
        b[i]=a[i]
    return b
print(dic([1,2,3,4,5]))






