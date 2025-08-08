#yield square and cube
'''def fun(n):
    yield n**2
    yield n**3
print(list(fun(5)))'''

'''def count_of(n):
    count=1
    while count<=n:
        yield count
        count+=1
for i in count_of(5):
    print(i)'''

'''def count_of(n):
    count=1
    while count<=n:
        yield count
        count+=1
for i in count_of(9):
    print(i)'''

#1 to 10
'''def cot (n):
    for i in range(1,n):
        yield i
for j in cot(11):
    print(j)'''
#Even number
'''def fun (n):
    for i in range(2,n+1,2):
          yield i
for i in fun(10):
    print(i)'''
#fibonacii
'''def fib (n):
    a,b=0,1
    for i in range (n):
        yield a
        a,b=b,a+b
print(list(fib(10)))'''

#square
'''def fun(n):
    for i in range(1,n+1):
        yield i**2
print(list(fun(10)))
##for j in fun(10):
##    print(j)

def chr(g):
    for i in g:
        yield i
for j in str ('hello'):
    print(j)'''
#generator comprehension

'''print(list(i**3 for i in range(1,21)))'''

'''print(list(i for i in range(1,101)if i%2==0 ))'''


'''l=['appie','for','a']
print(list(len(i)for i in l))'''

'''l='apple'
g=(i.upper()for i in l)
for i in g:
    print(i)'''

'''print(list(i**2 for i in range(1,51)if i%2==1))'''

'''a=list(input().split())
def fun(a):
    for i in range(len(a)):
        if a[i][0] in 'aeiou'and a[i][-1]in 'aeiou':
            yield(i,a[i])
print(list(fun(a)))'''

'''a=[1,2,3,4,5]
def fun(a):
    for i,j in enumerate(a):
        yield j**i
print(list(fun(a)))'''
#closure
'''def Demo(x):
    def sample (y):
        print(x+y)
    return sample
obj=Demo(5)
obj(10)'''

#Extra
'''def wel(w):
    def name(n):
        print(f"{w} {n}")
    return name
obj=wel("welcome")
obj("deepak")
obj("praveen")'''

#message
'''def Demo():
    def Sample(m):
        print(f"Hello{m}")
    return Sample
obj=Demo()
obj('Raja')'''

'''n=int(input("Enter a number"))
def Demo(n):
    def sample(n2):
        print(n**n2)
    return sample
oj=Demo(n)
oj(2)'''

'''def outer():
    count=0
    def inner():
        nonlocal count
        count+=1
        print(count)
    return inner
ok=outer()
ok()
ok()
ok()
ok()'''

'''def deposit(n):
    amount=1000
    def inner():
        nonlocal amount
        amount=amount+n
        print(amount)
    return inner
d=deposit()
deposit()'''

#Withdraw
'''def bank_account(initial_balance=0):
    balance = initial_balance

    def transaction():
        def deposit(amount):
            nonlocal balance
            if amount > 0:
                balance += amount
                return f"Deposited: ₹{amount}. New Balance: ₹{balance}"
            return "Deposit amount must be positive."

        def withdraw(amount):
            nonlocal balance
            if 0 < amount <= balance:
                balance -= amount
                return f"Withdrawn: ₹{amount}. New Balance: ₹{balance}"
            return "Insufficient funds or invalid withdrawal amount."

        def check_balance():
            return f"Current Balance: ₹{balance}"

        return deposit, withdraw, check_balance

    return transaction()
deposit, withdraw, check_balance = bank_account(1000)
print(deposit(500))
print(withdraw(300))
print(check_balance())'''

'''def outer():
    def inner(n):
        if n<=1:
            return n
        return inner (n-1)+inner (n-2)
    return inner
obj=outer()
print(obj(5))'''

#Iterator
n=[1,2,3,4,5]
n=iter(n)
print(next(n))
print(n.__next__())










                
    
          
