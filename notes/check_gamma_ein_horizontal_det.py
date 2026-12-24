import numpy as np
from scipy.integrate import quad
from threadpoolctl import threadpool_limits

def model(n,c):
    t=np.log(2*n)+np.euler_gamma-c
    def integrand(x):
        return (np.sqrt(1+np.exp(2j*x))*np.log(t+1j*x)).real
    return quad(integrand,0,np.pi/2,epsabs=1e-13,epsrel=1e-13)[0]*2/np.pi

def matrix(n,c):
    h=np.r_[0.,np.cumsum(1/np.arange(1.,2*n))]
    k=np.arange(n)
    d=h[n+k]-h[k]+h[n-1-k]-c
    a=np.subtract.outer(k.astype(float),k)
    np.fill_diagonal(a,1)
    np.divide(-1,a,out=a)
    np.fill_diagonal(a,d)
    return a

if __name__=="__main__":
    with threadpool_limits(limits=1):
        for n in (16,32,64,128,256,512,1024,2048):
            for c in (0,np.euler_gamma):
                s,l=np.linalg.slogdet(matrix(n,c))
                assert s>0
                print(n,c,round(l-n*model(n,c),10))
