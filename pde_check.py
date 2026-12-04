"""Independent numerical work check. Requires NumPy and SciPy.
No discretization or tail error certificate. The analytic bounds are in verify.py.
"""
import numpy as np
from scipy.linalg import solve_banded

def force(t,e):
    return 1+t+e*np.exp(-.5)*(np.sin(t)-(1+t)*np.sin(1.)/3)

def work(n,e):
    # Centered spatial differences for the probability current and
    # Crank-Nicolson in time, no current through domain boundaries.
    x=np.linspace(-10,11,2*n+1)
    dx=x[1]-x[0]
    y=(x[:-1]+x[1:])/2
    V=.5*x*x+e*(1-np.cos(x))
    p=np.exp(-V)
    p/=p.sum()
    mean0=p@x
    W=-force(0,e)*mean0
    for j in range(n):
        flow=force((j+.5)/n,e)-y-e*np.sin(y)
        right=(1/dx**2+flow/(2*dx))/(2*n)
        left=(1/dx**2-flow/(2*dx))/(2*n)
        out=np.r_[right,0]+np.r_[0,left]
        rhs=(1-out)*p
        rhs[1:]+=p[:-1]*right
        rhs[:-1]+=p[1:]*left
        M=np.stack([np.r_[0,-left],1+out,np.r_[-right,0]])
        p=solve_banded((1,1),M,rhs)
        mean1=p@x
        W-=(mean1+mean0)/2*(force((j+1)/n,e)-force(j/n,e))
        mean0=mean1
    assert abs(p.sum()-1)<1e-8
    return W-(3-force(1,e))*mean1

for e in (0.,.01):
    for n in (200,400,800,1600):
        w=work(n,e)
        print('epsilon=%g n=%4d W(b)=%.10f'%(e,n,w))
        if not e:assert abs(w+1.5)<1e-7
        else:assert -1.497305<w<-1.497124+3.8e-8
print("Independent discretization is consistent with the analytic interval.")
