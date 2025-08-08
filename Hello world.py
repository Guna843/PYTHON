    ##print('Hello world',end=' ')
##print('guna is a boy')

##print('2+3',end='=')
##print(2+3)

##print("door","libin","guna","siva",sep=".")
##print(84+7-5*3)


##print("Hi","Hi",sep="...",end="...")
##print("Hi")

##add=0
##even=0
##for i in range(1,20+1):
##    if i%2==0:
##        add=add+1
##        print(add)
##    else:
##         even=even+1

dict1={1:"veg",2:"non veg",3:"paneer"}
dict2={"veg":100,"non veg":200,"paneer":500}
for i in dict1:
    print(i,dict1[i])
a=int(input("Enter the choice:"))
b=dict2[dict1[a]]
print(dict1[a],b)
c=int(input("Enter the quantity:"))
total=b*c
print("Total amount:",total)
     
   
