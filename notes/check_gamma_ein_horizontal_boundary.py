from check_gamma_ein_horizontal_newton import newton, np, threadpool_limits
from scipy.linalg import expm,toeplitz

def boundary(n,z):
    k=np.arange(1,n)
    v=-(-1/np.sqrt(2.))**k/k
    h=np.log(2.)
    a=toeplitz(np.r_[h,v],np.r_[h,-v])
    theta=np.arange(16*n)*2j*np.pi/(16*n)
    symbol=h+2j*np.log(1+np.exp(theta)/np.sqrt(2.)).imag
    return (np.trace(expm(z*a))-n*np.exp(z*symbol).real.mean())/2

with threadpool_limits(limits=1):
    n=256
    e=np.linalg.eigvals(newton(n))-np.euler_gamma-np.log(n)
    for z,F in [(1,1),(2,0),(3,-1),(-1,.5)]:
        b=boundary(64,z)
        assert abs(b-boundary(128,z))<1e-10
        print(z,b,np.exp(e*z).real.sum()-n*F)
