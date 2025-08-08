'''a=["java","c","python","c++"]
for i in a:
    if i=="python":
         print("It is there in the list")
         break
else:
    print("It is not therer in the list")'''


       
for i in range(97,102):
    for j in range(97,102):
        if i>=j:
            print(chr(i),end=" ")
        else:
            print(" ",end=' ')
    print()

for i in range(97,102):
    for j in range(97,102):
        if i>=j:
            print(chr(j),end=" ")
        else:
            print(" ",end=' ')
    print()            
    
for i in range(97,102):
    for j in range(97,102):
        if i>=j:
            print(chr(i)+chr(j-32),end=" ")
        else:
            print(" ",end=' ')
    print()
