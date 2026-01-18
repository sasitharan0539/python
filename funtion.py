def add():
    a=3
    b=6
    c=a+b
    print(c)
add()
#subtraction
def sub():
    a=3
    b=6
    c=a-b
    print(c)
sub()
#multiplication
def mul():
    a=3
    b=6
    c=a*b
    print(c)
mul()
#division
def div():
    a=3
    b=6
    c=a/b
    print(c)
div()
#odd_even
def odd_even(a):
    
    if(a%4==0):
        print("the year is leep")
    else:
        print("it is not leap year")
b=2004
odd_even(b)
#pass_fail
def pass_fail():
    a=int(input("enter the mark"))
    if(a>=35):
        print("the mark is pass")
    else:
        print("u are fail")
pass_fail()
#passing data using function
def fun(msg):
    print("hello",msg)
fun("world")

#range
def print_range(r1,r2):
    for i in range(r1,r2):
        print(i)

a=int(input("enter the starting number"))
b=int(input("enter the ending number"))
print_range(a,b)