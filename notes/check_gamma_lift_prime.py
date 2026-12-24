"""Direct modular derivative tests for collapsing lift coordinates."""
from math import comb
from flint import nmod_mat

def data(d,M,p):
    # X'_d=-d exp(dt) X_d
    a=[1]
    for k in range(M-1):
        a.append(-d*sum(comb(k,i)*pow(d,k-i,p)*a[i] for i in range(k+1))%p)
    return a

def test(n,p):
    M=p*p
    x=data(n,M,p)
    y=data(n+1,M,p)
    z=[0]+[(n*(n+1)*(y[k]-x[k])+(k+1)*x[k])%p for k in range(M-1)]
    assert (x[1],z[1],x[p],z[p])==((-n)%p,1,(-2*n)%p,0)
    x[0]=0
    def mul(a,b):
        return [sum(comb(k,i)*a[i]*b[k-i] for i in range(k+1))%p for k in range(M)]
    xx=[1]+[0]*(M-1)
    A=[]
    for i in range(p):
        current=xx
        for j in range(p):
            A.append(current)
            current=mul(current,z)
        xx=mul(xx,x)
    r=nmod_mat(A,p).rank()
    assert (r==M)==(2*n%p!=0)
    return r

if __name__=="__main__":
    for p in [2,3,5,7,11]:
        print(p,[test(n,p) for n in [1,2,p-1,p,p+1]])
