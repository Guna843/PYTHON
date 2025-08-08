#write
'''import os
with open('filename','w')as file:
    file.write('sri')'''

#writeline
'''with open('filen','w')as file:
    file.writelines(["water\n","guna\n","tree\n","libin\n"])'''

#Note
'''import os
with open("multiplelines","w")as file:
    for i in range(1,11):
        file.write(f"{i}\n")'''


##import os
##n=input("Enter a content:")
##os.chdir(r"C:\Users\laptop\Desktop\python")
##with open ("bike","w")as ks:
##    ks.Write(n)
##
##
##import os
##os.chdir(r"C:\Users\laptop\Desktop\python")
##with open("helloguna.py","W")as ol
##    for i in range(1,6):
##        a=int(input("Enter a values":))
##        o1.write (str(a)+"\n")



dict1={1:"veg",2:"non veg",3:"paneer"}
dict2={"veg":100,"non veg":200,"paneer":700}
for i in dict1:
    print(i,dict1[i])
a=int(input("Enter a choice:"))
b=dict2[dict1[a]]
print(dict1[a],b)
c=int(input("Enter a quantity:"))
total=b*c
print("Total amount:",total)
























        
