import numpy as np
from scipy.special import loggamma
from scipy.integrate import simpson


def check(r,step):
    u=np.arange(0,36*np.sqrt(r)+120,step)
    u[0]=1e-15
    z=np.exp(1j*np.log(2)*u)
    theta=1-1/z
    C=1.
    for k in range(1,32):
        q=4.**(-k)
        C/=(1-q)**2
        theta*=(1-z*q)/(1-q)
        if k<r:
            theta*=1-q/z
    s=2*r+1j*u
    D=np.exp(loggamma(s)-loggamma(1+s/2)-loggamma(2*r)+loggamma(1+r)
             -1j*u*np.log(2*np.sqrt(r)))
    F=1j*D*theta/np.tanh(np.pi*u/2)
    if r<75:
        F+=1j*(-1)**r*(s*(s-1)-1)/s*theta*np.exp(loggamma(1+r)-loggamma(2*r)
                  -1j*u*np.log(2*np.sqrt(r)))/np.sinh(np.pi*u/2)
    def at(h):
        return simpson((F*np.exp(-1j*h*u)).real,x=u)/C
    return np.array([at(-.25),at(0),at(.25),simpson((F*(-1j*u)).real,x=u)/C/r])


if __name__=='__main__':
    for r in [8,16,32,64,128,256,512,1024]:
        a,b=check(r,.02),check(r,.01)
        assert max(abs(a-b))<1e-6
        print(r,np.round(a,6))
