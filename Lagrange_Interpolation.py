#Lagrange interpolating polynomial
import numpy as np
import matplotlib.pyplot as plt

xx=[2,8,15,18]
yy=[23,12,45,53]
n=len(xx)

cc=[]
for i in range(n):
    m=1
    for j in range(n):
        if j!=i:
            m=m*(xx[i]-xx[j])
    c=yy[i]/m
    cc.append(c)

def pol(x):
    y=0
    for i in range(len(cc)):
        p=1
        for j in range(len(cc)):
            if i!=j:
                p=p*(x-xx[j])
        y+=cc[i]*p

    return y

xi,xf=0,20
n=1000
h=(xf-xi)/(n-1)

xp,yp=[],[]
for i in range(n):
    x=xi+i*h
    y=pol(x)
    xp.append(x)
    yp.append(y)

plt.axhline()
plt.axvline()
plt.grid()
plt.xlabel('x $\\rightarrow$')
plt.ylabel('f(x) $\\rightarrow$')
plt.title('Lagrange Interpolating Polynomial')
plt.plot(xx,yy,'o',label='Given points')
plt.plot(xp,yp,label='Interpolating polynomial')
plt.legend(loc='best')
plt.show()