#Finding root of an equaton by Newton Raphson method

import numpy as np
import matplotlib.pyplot as plt

def f(x):
    y=x**2-11
    return y

def deri(x):
    d=2*x
    return d

xi=0
xf=10
n=100

xx=np.linspace(xi,xf,n)
yy=xx**2-11

plt.plot(xx,yy)
plt.axhline()
plt.axvline()
plt.show()


err=1
eps=0.0001
x=100
u=0

count=0

while err>eps:
    y=f(x)
    err= abs(y-u)
    u=y

    x = x-(f(x)/deri(x))
    count+=1
print(f"\033[1;36m┌{'─'*40}┐\033[0m\n"
      f"\033[1;36m│\033[0m \033[1;33mNewton-Raphson Method Results\033[0m         \033[1;36m│\033[0m\n"
      f"\033[1;36m├{'─'*40}┤\033[0m\n"
      f"\033[1;36m│\033[0m  Root (x)        : \033[1;32m{x:<18.8f}\033[0m \033[1;36m│\033[0m\n"
      f"\033[1;36m│\033[0m  Iterations      : \033[1;35m{count:<18d}\033[0m \033[1;36m│\033[0m\n"
      f"\033[1;36m└{'─'*40}┘\033[0m")

'''print('The root of the equation is ', x, ' ; ','count=', count)'''
