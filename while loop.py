##n=1
##for i in range(1,3):
##    print("week:",i)
##    for j in range(1,4):
##        print("day:",i)
##

##for i in range(5):
##    for j in range(5):
##        print (f"({i},{j})",end=' ')
##    print()

##'''for i in range(1,5):
##   for j in range(1,5):
##        print (i,j)'''
##
##'''k=5
##for i in range(1,3):
##    print("week",i)
##    k-=1
##    for j in range(1,k):
##        print("day",j)'''
##
##'''for i in range(2,3):
##    for j in range(1,11):
##        print(f"{i}*{j}={i*j}")'''
##
##'''for i in range(2,3):
##    for j in range(1,11):
##        print(i*j)'''
##
##'''n=5
##for i in range (1,n+1):
##    for j in range(n-i):
##        print('  ',end='')
##    for k in range(i):
##        print('* ',end='')
##    print()'''

##'''n=5
##for i in range(1,n+1):
##    print(' '*(n-i),end=' ')
##    print(' * '*i,end=' ')
##    print()
##for j in range (n-1,0,-1):
##     print('  '*(n-j),end=' ')
##     print(' *  '*i,end=' ')
##     print()'''
     
##n=5
##for i in range(1,n+1):
##     print('* '*i,end=' ')
##     print()
##for j in range (n-1,0,-1):
##     print(' *'*j,end='  ')
##     print()


##for i in range(5):i=2
##    for j in range(5):j=1
##        print("*",end=' ')
##    print()


'''n=5
for i in  range(n):
    for j in range(n):
        if i==0 or j==0 or i==n-1 or j==n-1:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print()

n=5
for i in  range(n):
    for j in range(n):
        if j==0 or i==n-1 or i==j:
            print("*",end=' ')
        else:
            print(' ',end=' ')
    print() 


    
n=5
for i in range (n):
    for j in range (n):
        if i==n//2 or j==n//2:
             print("*",end=' ')
        else:
            print(' ',end=' ')
    print()

n=5
for i in range (n):
    for j in range(n):
        if i==0 or j==0 or i+j==n-1:
            print("*",end=' ')
        else:
             print(' ',end=' ')
    print()

n=5
for i in range (n):
    for j in range(n):
        if j==n-1 or i==n-1 or i+j==n-1:
            print("*",end=' ')
        else:
             print(' ',end=' ')
    print()
n=5
for i in range (n):
    for j in range(n):
        if i==0 or j==n-1 or i==j:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()'''

'''n=5
for i in range (1,n+1):
    for j in range(1,2*n+1):
        if i>=j or j>2*n-i:
            print('*',end='')
        else:
            print(' ',end='')
    print()            

n=5
for i in range (n-1,0,-1):
    for j in range(1,2*n+1):
        if i>=j or j>2*n-i:
            print('*',end='')
        else:
            print(' ',end='')
    print()'''

'''for i in range (1,6):
    if i==3:
        print(i)
        
else:
    print("finished")'''


'''lst=[1,2,3,4]
lst.insert(2,100)
print(lst)

lst=[1,2,3]
lst.extend("gunasekaran")
print(lst)'''

'''lst=[1,2,3,4,5]
lst.remove(5)
print(lst)'''

#pop
'''lst=[1,2,3,4]
lst.pop(1)
print(lst.pop(1))
print(lst)'''

#clear
'''lst=[1,2,3,4]
lst.clear()
print(lst.clear())
print(lst)'''

#count
'''lst=['l','i','b','i','n']
lst.count('i')
print(lst.count('i'))
print(lst)'''

#Index()
'''lst=[1,2,3,"hello",1,2]
print(lst.index(2,0,4))
print(lst)'''

#sort int
'''lst=[1,2,3,4,5]
lst.sort()
print(lst)

#sort string
lst=["apple", "carrot","boy","don"]
lst.sort(reverse=True)
print(lst)

lst=["amazon","Amazon","facebook","Facebook"]
lst.sort(key=len)
print(lst)

lst=["amazon","Amazon","facebook","Facebook","helo","gu"]
lst.sort(key=len)
print(lst)'''

#reverse
'''lst=[1,2,3,4,5]
lst.reverse()
print(lst)
 
#copy
lst=[1,2,3,4,5]
lst1=lst
print(lst1)'''

'''from copy import deepcopy
l1=[1,2,[3,4]]
l2=deepcopy(l1)
l1[0]=11
l2[1]=22
print(l1)
print(l2)'''

'''for i in range(10):
    for j in range(5):
        print((i,j),end=' ')
    print()'''

'''n={1,1,2,3,4}
print(n)
print(set())
s={}
print(s)'''

'''m=[1,2,3,4]
j=m[2]
print(j)'''
#union 
'''s1={1,2,3}
s2={4,5,6}
s1.union(s2)
print(s1.union(s2))'''

#update
'''s={1,2,3,3}
s1={5,6,7,8}
s.update(s1)
print(s)'''

#intersection

'''s1={1,2,3}
s2={4,5,6,3}
n=s1.intersection(s2)
print(s1.intersection(s2))
print(n)'''

#intersection update

'''s1={1,2,3}
s2={4,5,6,}
n=s1.intersection_update(s2)
print(s1.intersection update(s2))
print(n)'''
#symmetric difference
'''s1={1,2,3}
s2={1,4,5}
n=s1.symmetric_difference(s2)
print(n)'''
#symmetric difference update
'''s1={1,2,3}
s2={1,4,5}
s1.symmetric_difference_update(s2)
print(s1)'''

#Add element in sec
'''s1={1,2,3}
s1.add(5)
print(s1)'''

#update
'''s1={1,2,3}
s1.update([4])
print(s1)'''

'''s1={1,2,3}
s1.discard(5)
print(s1)'''

'''s1={1,2,3}
s1.pop()
print(s1)'''

'''s1={1,2,3}
s1.clear()
print(s1)'''

'''s1={1,2,3}
n=s1.issuperset([1])
print(n)'''

s1={1,2,3}
n=s1.isdisjoint([5])
print(n)
s1={1,2,3}
n=s1.issuperset([1,2,3,4,5])
print(n)



 




        



        

    
   

