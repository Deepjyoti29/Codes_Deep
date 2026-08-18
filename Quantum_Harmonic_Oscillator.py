#Quantum Harminic Oscillator
# d²y/dx² + ((1/2)kx²-Ey)=0
#BC- y(-1)=0 , y(1)=0
#dy/dx(x=0)=1 (Assumed)

import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate

def f(x,y,z,E):
    return 2*(((1/2)*(1)*(x**2))-E)*y #dz/dx

xi,xf=-4.5,4.5
yi,yf=0,0
n=5000
h=(xf-xi)/(n-1)

x=xi
y=yi
z=0.01

def soln(x,y,z,E):
    xx,yy=[],[]
    xx.append(x)
    yy.append(y)
    for i in range(1,n):
        ya=y
        y=y+h*z
        z=z+h*f(x,ya,z,E)
        x+=h 
             
        xx.append(x)
        yy.append(y)        

    return xx,yy       

E1,E2=0.5,3.5
k=10000
d=(E2-E1)/(k-1)

EE=[]
SS=[]

for j in range(0,k):
    E=E1+j*d
    w=soln(x,yi,z,E)
    xx,yy=w[0],w[1]    

    EE.append(E)
    SS.append(yy[-1])

EEV=[]
for i in range(0,k-1):
    if SS[i]*SS[i+1]<0:
        EEV.append(EE[i])

#EEV=[0.5,1.5]

l=len(EEV)

for i in range(l):      
    psi=soln(x,yi,z,EEV[i])
    gg,hh=psi[0],psi[1]
    hh=np.array(hh)

    N=integrate.simpson(hh*hh)
    hh= hh/(np.sqrt(N))

    plt.plot(gg,hh)    

#for z in [1,2]:
#   uu,vv=w=soln(x,yi,z,EEV[0])
#   plt.plot(uu,vv)

#plt.axis([1,5,-1000,1000])
#plt.plot(EE,SS,color='green')

plt.xlabel('Energies$\\rightarrow$')
plt.ylabel('y(x=a)$\\rightarrow$')
plt.axhline()
plt.axvline()
plt.title('Harmonic Oscillator')
plt.xlabel('x$\\rightarrow$')
plt.ylabel('$\psi(x)\\rightarrow$')

plt.show()
print(EEV)