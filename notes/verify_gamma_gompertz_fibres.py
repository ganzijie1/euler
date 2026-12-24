from math import gcd,lcm,isqrt
from flint import fmpq,fmpz_mat


def test(n,m=0):
    d=n-1
    size=(3*d+1)|1
    width=2*d+size+3
    L=lcm(*range(1,m+d+width+1))
    p,q=[fmpq(0),fmpq(1)],[1,2]
    for j in range(1,m+d+width):
        p.append(2*(j+1)*p[-1]-j*j*p[-2]-1+fmpq(2,j+1))
        q.append(2*(j+1)*q[-1]-j*j*q[-2])
    def data(a,b):
        v=[int(L*(b*p[i]-a*q[i])) for i in range(m,len(p))]
        A=fmpz_mat([[v[i+j] for j in range(width)] for i in range(n)])
        span=A.transpose().hnf()
        basis=fmpz_mat([[span[i,j] for j in range(n)] for i in range(n)])
        g=abs(int(basis.det()))
        assert g and (2*L*b)%basis.snf()[n-1,n-1]==0
        D=abs(int(fmpz_mat([[v[i+j] for j in range(width-n,width)] for i in range(n)]).det()))
        assert D%g==0
        return g,D//g
    g0,T0=data(0,1)
    records=[]
    for b in range(1,1+max(3,2**(isqrt(n)//2))):
        for a in range(b+1):
            if gcd(a,b)>1:
                continue
            g,T=data(a,b)
            assert g0*(2*b)**n%g==0 and g*2**n%g0==0
            consumed = prod_bound(n,b)
            assert g*consumed%(b**n*g0)==0
            if b<=2**(isqrt(n)//2):
                records.append((T,a,b))
    T,a,b=min(records)
    print(n,m,a,b,T*2**(isqrt(9*n**3)//2)>T0,flush=True)


def prod_bound(n,b):
    from math import factorial,prod
    return prod(2*b//gcd(2*b,factorial(j//2)) for j in range(n))


if __name__=="__main__":
    for n in (2,3,4,5,6,8,10,12,16,20):
        test(n)
