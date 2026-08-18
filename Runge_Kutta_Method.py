#Solution of Differential Equation by Runge-Kutta Method
import numpy as np
import matplotlib.pyplot as plt

def f(x,y):
    return -y

xi,y=0,1 #Initial conditions
xf=5
n=1000
h=(xf-xi)/(n-1)

xx,yy=[],[]

for i in range(n):
    x=xi+i*h
    f0=f(x,y)
    y1=y+h*f0
    x1=x+h
    f1=f(x1,y1)
    y+=h*((f0+f1)/2)

    xx.append(x)
    yy.append(y)

plt.axhline()
plt.axvline()
plt.grid()
plt.title('Solution of Differential Equation by Runge-Kutta Method')
plt.xlabel('x $\\rightarrow$')
plt.ylabel('y $\\rightarrow$')
plt.plot(xx,yy,'g',label='Solution of dy/dx=-y')
plt.legend()
plt.show()