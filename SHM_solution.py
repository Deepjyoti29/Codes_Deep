#Solution of SHM
import numpy as np
import matplotlib.pyplot as plt

def f(x,y,z,w):
	return -(w**2)*y  #dz/dx
	

def shm(xi,y,z,w):

	h=(xf-xi)/(n-1)
	x=xi
	xx=[]
	yy=[]

	xx.append(x)
	yy.append(y)

	for i in range(1,n):
		ya=y
		y=y+h*z
		z=z+h*f(x,ya,z,w)
		x=xi+i*h
	
		xx.append(x)
		yy.append(y)
	
	return xx,yy

xi=0
xf=15
y=2
z=0
w=1
n=1000

xx,yy=shm(xi,y,z,w)	

plt.axhline()
plt.axvline()
plt.title('Simple Harmonic Motion')
plt.xlabel('Time $\\rightarrow$')
plt.ylabel('Displacement $\\rightarrow$')
plt.plot(xx,yy,color='green')
plt.show()