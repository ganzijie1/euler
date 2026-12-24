import numpy as np
from scipy.special import gammaln
from sympy import primitive_root

def test(p,target):
    g=int(primitive_root(p))
    t=np.empty(p-1,dtype=int)
    x=1
    for i in range(p-1):
        t[i]=x
        x=x*g%p
    x=t/p
    L=np.fft.fft(np.pi/(2*p)/np.tan(np.pi*x))[1::2]
    L0=-np.fft.fft(x)[1::2].conj()
    V=np.log(2*np.pi)-np.fft.fft(gammaln(x))[1::2].conj()/L0
    U=V+np.euler_gamma
    assert np.max(abs(abs(L)-np.pi*abs(L0)/np.sqrt(p)))<1e-8
    mu=U.mean().real
    var=U.var()
    f=1+(target-mu)*(U.conj()-mu)/var
    assert abs((f*U).mean()-target)<1e-8
    w=np.zeros(p-1,complex)
    w[1::2]=f/L
    b=np.empty(p,complex)
    b[t]=np.fft.fft(w)/len(f)
    k=np.arange(1,(p+1)//2)
    c=b[k]*np.pi/(p*np.tan(k*np.pi/p))
    assert abs(c.sum()-1)<1e-8
    print(p,round(p*np.mean(abs(f)**2)/len(f),6),*(round(p**2*c[(p-a)//2-1].real,7) for a in [3,5]))

if __name__=='__main__':
    for target in [np.euler_gamma,0.5]:
        print('target',target)
        for p in [1009,10007,100003,1000003]:
            test(p,target)
        T=0.805209820228414
        print('limit',2*(1+target**2/T),*(-np.pi**2*target*(1-a**-2)*np.log(a)/(4*T) for a in [3,5]))
