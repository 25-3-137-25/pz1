x1 = -2
x2 = 3
dx = 1

a = -1
b = 2
c = 1


def f(x,a,b,c):
    if c>0 and x>0:
        return (b*x) // c
    if a < 0:
        return a*(x**2)
    else:
        return (a+b)*x - c

x = x1
while x <= x2:
    print(f(x,a,b,c))
    x+=dx