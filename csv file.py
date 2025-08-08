##import os
##import csv
##os.chdir(r'C:\Users\laptop\Desktop\python')
##with open("WHO-COVID-19-global-daily-data (1).csv","r")as a:
##    b=csv.render(a)
##    print(list(b))


##import os
##import csv
##os.chdir(r'C:\Users\laptop\Desktop\python')
##with open("WHO-COVID-19-global-daily-data (1).csv","r")as a:
##    b=csv.DictReader(a)
##    print(list(b))

##import os
##import csv
##os.chdir(r'C:\Users\laptop\Desktop\python')
##with open("WHO-COVID-19-global-daily-data (1).csv","r")as a:
##    b=csv.reader(a)
##    for i in b:
##        print(i[2],i[4],i[6])

 
##import os
##import csv
##os.chdir(r'C:\Users\laptop\Desktop\python')
##with open("file_guna.csv","r",newline='')as a:
##    b=csv.writer(a)
##    b.writerow([2,3,4,5])
##    b.writerow([2,3,4,5])

#Raise
##class AgeError(Exception):
##    pass
##age=int(input())
##if age>=18:
##    print("eligible")
##else:
##    raise AgeError("not eligible")

##class subjectError(Exception):
##    pass
##tamil=int(input())
##english=int(input())
##maths=int(input())
##if tamil=35 and english>=35 and maths>=35:
##    print("clear")
##else:
##    raise.subjectError("not clear")

##import random
##otp=''.join([str(random.randint(0,9))for i in range(6)])
##print(otp)


##from datetime import datetime
##a=datetime.now()
##print(a)

##from datetime import date
##a=date.today()
##print(a)

##from datetime import datetime
##a=datetime.now().time()
##print(a)

##from datetime import date
##a=date.today()
##print(a)


##from datetime import datetime
##a=datetime.now().time()
##print(a)


##from datetime import datetime
##print(datetime.now().strftime('%y-%m-%d'))


##from datetime import datetime
##a="25-06-25 15:30"
##c=datetime.strptime(a,"%y-%m-%d %H:%M")
##print(c)


##from datetime import datetime
##a=datetime.today().weekday()
##print(a)
##if a==5 or a==6:
##    print("week end")
##else:
##    print("week Day")

##Multi threading
##class Hello:
##    def run(self,n):
##        print("threding")
##class Hi:
##    def run(self,n):
##        print("hi")
        
##t1=Hello()
##t2=Hi()
##t1.run(5)
##t2.run(5)

##from threading import Thread
##class Hello(Thread):
##    def run(self):
##        for i in range(5):
##            print("Hello")
##
##class Hi(Thread):
##    def run(self):
##        for i in range(5):
##            print("Hi")

##t1=Hello()
##t2=Hi()
##t1.start()
##t2.start()

##from threading import Thread
##from time import sleep
##class Hello(Thread):
##    def run(self):
##        for i in range(5):
##            print("Hello")
##            sleep(1)

##class Hi(Thread):
##    def run(self):
##        for i in range(5):
##            print("Hi")
##            sleep(1)

##t1=Hello()
##t2=Hi()
##t1.start()
##sleep(20)
##t2.start()


##from threading import Thread
##from time import sleep
##class Hello(Thread):
##    def run(self):
##        for i in range(5):
##            print("Hello")
##            sleep(1)
##
##class Hi(Thread):
##    def run(self):
##        for i in range(5):
##            print("Hi")
##            sleep(1)

##t1=Hello()
##t2=Hi()
##t1.start()
##sleep(5)
##t2.start()
##t1.join()
##t2.join()


##import threading
##import time
##def demo():
##    print(f" Active thread:{threading.current_thread().name}")
##    time.sleep(1)
##print(f" Main thread:{threading.current_thread().name}")
##t1=threading.Thread(target=demo,name="worker1")
##t2=threading.Thread(target=demo,name="worker2")
##t1.start()
##t2.start()      
##t1.join()          
##t2.join()
##t=threading.current_thread()
##print(t.name)
##print(t.ident)
##print(t.is_alive())

#thread
##import threading
##import time
##def demo():
##    print("{thread.active_count()}started")
##    time.sleep(1)
##print("{thread.active_count()}finished")
##t1=threading.Thread(target=demo,name="worker1")
##t2=threading.Thread(target=demo,name="worker2")
##t1.start()
##t2.start()
##print(threading.active_count())
##t1.join()
##t2.join()
##print(threading.active_count())

##not run
##from multiprocessing import Process
##def demo():
##    for i in range(5):
##        print(f"number:{i}")
##if True:
##    a=Process(target=demo)
##    a.start()
##    a.join()

##not run
##from multiprocessing import Process,Queue
##def demo(a):
##    a.put('process')
##if True:
##    a=Queue()
##    s=Process(target=demo,args=(a,))
##    s.start()
##    print(a.get())
##    s.join()

#syncronous
##from time import sleep
##def demo():
##    print('Hello')
##    sleep(1)
##def demo1():
##    demo()
##    print("Hello")
##demo1()    

##import asyncio
##from time import sleep
##
##async def demo():
##    print('Hello')
##    asyncio.await sleep(1)
##async def demo1():
##    await demo()
##    print("Hello")
##demo1()


##import time
##def demo():
##    print("Hello")
##    time.sleep(1)
##    print("bye")
##def main():
##    for i in range(3):
##        demo()
##start=time.perf_counter()
##main()
##end=time.perf_counter()-start
##print(end)
##print(f"{end:0.2f}")


import asyncio
asyic def demo():
    print("Hello")
aswinit    



       
