##n=input("Enter a password:")
##i=0
##u_count=0
##l_count=0
##n_count=0
##s_count=0
##if len(n) >=8:
##      while i<len(n):
##             if 'A' <= n[i]<='z':
##                 u_count+=1
##             elif 'a' <= n[i]<='z':
##                 l_count+=1
##             if '0' <= n[i]<='9':
##                  n_count+=1
##             else:
##                  s_count+=1
##             i+=1
##      if u_count>=2 and l_count>=2 and n_count>=2 and s_count>=2:
##            print("Valid")
##      else:
##            print("not valid ")
##else:
##    print("not valid")


##import qrcode
##
##data ="Hello,world"
##qr = qrcode.Qrcode(
##      version=1,
##      error_correction=qrcode.copnstants.ERRROR_CORRECT_L,
##      box_size=10,
##      border=4,
##)
##qr.add_date(date)
##qr.make(fit=True)
##
##img=qr.make(fill_color="black",back_color="white")
##img.saver("qrcode.png")
##
'''i=0
while i<=5:
    i=i+1
    print(i)'''
'''i=6
while i>1:
    i=i-1
    print(i)'''

'''i=1
while i<10:
    i=i+1
    if(i%2!=1):
        print(i)'''

'''i=1
while i<=10:
    i=i+1
    if(i%2==0):
        print(i)'''







