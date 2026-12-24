from math import comb, factorial
from flint import fmpq,fmpq_mat
from check_gamma_ein_horizontal_det import model, np, threadpool_limits

def check(n):
    h=[fmpq(0)]
    for k in range(1,2*n):
        h.append(h[-1]+fmpq(1,k))
    u=fmpq_mat([[fmpq(1,factorial(n+i-j)) for j in range(n)] for i in range(n)])
    t=fmpq_mat([[u[i,j]*h[n+i-j] for j in range(n)] for i in range(n)])
    c=fmpq_mat([[fmpq(comb(i,j),factorial(n+i)) for j in range(n)] for i in range(n)])
    b=fmpq_mat(n,n)
    for i in range(n):
        b[i,i]=h[n+i]
        for j in range(i):
            b[j,i]=fmpq((-1)**(i-j),i-j)
            b[i,j]=-b[j,i]*fmpq(comb(n+j,j),comb(n+i,i))
    assert t*u.inv()*c==c*b

def newton(n):
    b=np.diag(np.cumsum(1/np.arange(1.,2*n))[n-1:])
    v=np.ones(n)
    for s in range(1,n):
        j=np.arange(s,n)
        v=v[:-1]*np.sqrt(j/(j+n))
        b[j,j-s]=(-1)**(s-1)*v/s
        b[j-s,j]=-b[j,j-s]
    return b

if __name__=="__main__":
    for n in range(1,31):
        check(n)
    with threadpool_limits(limits=1):
        for n in (32,64,128,256,512,1024):
            a=np.linalg.eigvals(newton(n))-np.euler_gamma-np.log(n)
            assert max(abs(a.imag))<np.pi/2
            print(n,round(np.exp(a).real.sum()-n,9),
                  round(np.exp(2*a).real.sum(),9),
                  round(np.log(n)**2*(np.log(abs(a+np.log(n))).sum()-n*model(n,np.euler_gamma)),8))
