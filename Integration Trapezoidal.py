#Integration of e^(-x^2) using Trapezoidal method

import numpy as np

def trap(xi,xf,n):
    h=(xf-xi)/(n-1)

    xx=[]
    yy=[]

    for i in range(n):
        x=xi+i*h
        y=np.exp(-x**2)
        xx.append(x)
        yy.append(y)

    s1=0
    for i in range(1,n-1):
        s1 += yy[i]
    s1=s1*2

    s=yy[0]+s1+yy[n-1]
    s=s*(h/2)

    return s

xi=-5
xf=5
n=100

y=trap(xi,xf,n)

print('The result of the integration is',y)
