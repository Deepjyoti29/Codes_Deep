#integration of e^(-x^2) using Simpson method

import numpy as np

def simp(xi,xf,n):
    h=(xf-xi)/(n-1)
    xx=[]
    yy=[]
    for i in range(n):
        x = xi + i*h
        xx.append(x)
        y = np.exp(-x*x)
        yy.append(y)

    s1=0
    for i in range(1,n-1,2):
        s1 += yy[i]
    s1=4*s1

    s2=0
    for i in range(2,n-2,2):
        s2 += yy[i]
    s2=2*s2

    s= yy[0]+s1+s2+yy[n-1]
    s= s*(h/3)

    return s

xi=-5
xf=5
n=101

y = simp(xi,xf,n)

print('The result of the integration is',y)

