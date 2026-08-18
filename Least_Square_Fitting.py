#Least Square Fitting (Straight Line)
import numpy as np
import matplotlib.pyplot as plt
xx=np.array([2.95,3.02,3.07,3.11,3.17,3.19,3.21,3.24,3.26,3.27,3.29,3.30,3.31,3.32,3.33,3.35])
yy=np.array([2.30,2.53,2.72,2.89,3.05,3.18,3.29,3.39,3.49,3.57,3.65,3.73,3.79,3.86,3.92,3.98])
n=len(xx)

Sx=np.sum(xx)
Sy=np.sum(yy)
Sxx=np.sum(xx*xx)
Sxy=np.sum(xx*yy)

m=((Sx*Sy)-(n*Sxy))/((Sx*Sx)-(n*Sxx))
c=((Sx*Sxy)-(Sxx*Sy))/((Sx*Sx)-(n*Sxx))

plt.axis([2.9,3.4,2,4.25])
plt.grid()
plt.title('STEPHANs LAW CURVE (Straight Line Fitting)')
plt.xlabel('ln(T) $\\rightarrow$')
plt.ylabel('ln(P) $\\rightarrow$')
plt.plot(xx,yy,'.',label=('Experimental data'))
plt.plot(xx,m*xx+c,label='Straight Line Fit')
plt.legend(loc='best')
plt.show()