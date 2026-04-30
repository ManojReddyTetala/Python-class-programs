#without arg & without return values
def add():
    a=10
    b=20
    sum=a+b
    print(sum)
add()


#without arg & with return values
def add():
    a=10
    b=20
    c=a+b
    return c
sum=add()
print(sum)


#with arg & without return values
def add(a,b):
    c=a+b
    print(c)
add(50,50)


#with arg & with return values
def add(a,b):
    c=a+b
    return c
print(add(50,60))
